/* Standalone external primal feasibility checker for AMPL .nl models using ASL.
 *
 * Usage:
 *   nl_check MODEL.nl POINT_FILE [--f64] [--reported-obj VAL]
 *            [--write-raw-f64 PATH] [--write-polished-f64 PATH]
 *
 * Reads the exact .nl file through classic AMPL Solver Library (libasl),
 * loads a candidate primal vector in .nl column order from an AMPL text .sol
 * file (or a raw IEEE-754 float64 file with --f64), evaluates both the raw
 * point and the MINLPLib-polished point (discrete variables rounded to nearest
 * integer, all variables clamped to finite bounds), and prints one JSON object
 * to stdout.
 *
 * Note on AMPL .sol Options: SCIP (-AMPL) and discopt_worker.py emit standard
 * integer option blocks without a trailing `vbtol` float line; `.sol` files
 * containing an ASL `vbtol` float line are not supported here.
 */
#include <ctype.h>
#include <errno.h>
#include <float.h>
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "asl.h"
#include "nlp.h"

typedef struct {
    int var;
    double ref;
} SosMember;

typedef struct {
    int id;          /* > 0: SOS1, < 0: SOS2 */
    int count;
    int cap;
    SosMember *members;
} SosGroup;

typedef struct {
    int eval_errors;
    int obj_error;
    int first_error_con;
    int has_obj;
    double obj_eval;
    double obj_diff;
    int has_obj_diff;
    double max_bound_abs;
    double max_bound_rel;
    int worst_bound_var;
    double max_int_viol;
    int worst_int_var;
    double max_cons_abs;
    double max_cons_rel;
    double max_cons_jac;
    int worst_cons_abs;
    int worst_cons_rel;
    int worst_cons_jac;
    double max_sos_viol;
    int worst_sos_group;
} EvalSummary;

static void json_escape(FILE *out, const char *s) {
    fputc('"', out);
    for (; s && *s; ++s) {
        unsigned char c = (unsigned char)*s;
        if (c == '"') fputs("\\\"", out);
        else if (c == '\\') fputs("\\\\", out);
        else if (c == '\n') fputs("\\n", out);
        else if (c == '\r') fputs("\\r", out);
        else if (c == '\t') fputs("\\t", out);
        else if (c < 0x20) fprintf(out, "\\u%04x", c);
        else fputc(c, out);
    }
    fputc('"', out);
}

static void json_num(FILE *out, double v) {
    if (isfinite(v)) {
        fprintf(out, "%.17g", v == 0.0 ? 0.0 : v);
    } else {
        fputs("null", out);
    }
}

static void emit_error_json(const char *status, const char *reason) {
    fputs("{\"status\":", stdout);
    json_escape(stdout, status);
    fputs(",\"reason\":", stdout);
    json_escape(stdout, reason ? reason : "");
    fputs("}\n", stdout);
}

static int cmp_sos_member(const void *a, const void *b) {
    const SosMember *ma = (const SosMember *)a;
    const SosMember *mb = (const SosMember *)b;
    if (ma->ref < mb->ref) return -1;
    if (ma->ref > mb->ref) return 1;
    return (ma->var > mb->var) - (ma->var < mb->var);
}

static SufDesc *find_var_suffix(ASL *asl, const char *name) {
    for (SufDesc *sd = asl->i.suffixes[ASL_Sufkind_var]; sd; sd = sd->next) {
        if ((sd->kind & ASL_Sufkind_input) && strcmp(sd->sufname, name) == 0) {
            return sd;
        }
    }
    return NULL;
}

/* Read one line stripped of trailing \r\n into a dynamically sized buffer.
 * Returns 1 on success, 0 on EOF before any character, -1 on allocation failure. */
static int read_line_buf(FILE *f, char **buf, size_t *cap) {
    if (!*buf) {
        *cap = 256;
        *buf = (char *)malloc(*cap);
        if (!*buf) return -1;
    }
    size_t len = 0;
    int ch;
    while ((ch = fgetc(f)) != EOF) {
        if (len + 2 > *cap) {
            size_t ncap = (*cap) * 2;
            char *nbuf = (char *)realloc(*buf, ncap);
            if (!nbuf) return -1;
            *buf = nbuf;
            *cap = ncap;
        }
        if (ch == '\n') break;
        (*buf)[len++] = (char)ch;
    }
    if (ch == EOF && len == 0) return 0;
    while (len > 0 && (*buf)[len - 1] == '\r') --len;
    (*buf)[len] = '\0';
    return 1;
}

static int parse_strict_int(const char *s, long *out) {
    while (isspace((unsigned char)*s)) ++s;
    if (!*s) return 0;
    errno = 0;
    char *end = NULL;
    long v = strtol(s, &end, 10);
    if (errno != 0 || end == s) return 0;
    while (isspace((unsigned char)*end)) ++end;
    if (*end != '\0') return 0;
    *out = v;
    return 1;
}

static int parse_strict_double(const char *s, double *out) {
    while (isspace((unsigned char)*s)) ++s;
    if (!*s) return 0;
    errno = 0;
    char *end = NULL;
    double v = strtod(s, &end);
    if (end == s) return 0;
    while (isspace((unsigned char)*end)) ++end;
    if (*end != '\0') return 0;
    if (!isfinite(v)) return 0;
    *out = v;
    return 1;
}

/* Read primal vector from a standard AMPL text .sol file.
 * Returns:
 *   0  on success
 *   1  if .sol explicitly reports 0 primal values (no incumbent)
 *  -1  on I/O, format, truncation, or dimension error (reason written to errbuf)
 */
static int read_ampl_sol(const char *path, int expected_ncon, int expected_nvar,
                         double *x, char *errbuf, size_t errlen) {
    FILE *f = fopen(path, "r");
    if (!f) {
        snprintf(errbuf, errlen, "cannot open sol file: %s", strerror(errno));
        return -1;
    }
    char *line = NULL;
    size_t cap = 0;
    int rc;

    /* 1. Skip message header up to the first empty line. */
    int saw_blank = 0;
    while ((rc = read_line_buf(f, &line, &cap)) == 1) {
        if (line[0] == '\0') {
            saw_blank = 1;
            break;
        }
    }
    if (rc < 0) {
        snprintf(errbuf, errlen, "out of memory reading sol header");
        free(line);
        fclose(f);
        return -1;
    }
    if (!saw_blank) {
        snprintf(errbuf, errlen, "truncated sol file: missing blank line after message");
        free(line);
        fclose(f);
        return -1;
    }

    /* 2. Optional "Options" block followed by 4 count lines: ncon, ndual, nvar, nprimal. */
    rc = read_line_buf(f, &line, &cap);
    if (rc != 1) {
        snprintf(errbuf, errlen, "truncated sol file before counts");
        free(line);
        fclose(f);
        return -1;
    }
    if (strcmp(line, "Options") == 0) {
        if (read_line_buf(f, &line, &cap) != 1) {
            snprintf(errbuf, errlen, "truncated sol Options count");
            free(line);
            fclose(f);
            return -1;
        }
        long nopts = 0;
        if (!parse_strict_int(line, &nopts) || nopts < 0 || nopts > 64) {
            snprintf(errbuf, errlen, "invalid sol Options count");
            free(line);
            fclose(f);
            return -1;
        }
        for (long k = 0; k < nopts; ++k) {
            if (read_line_buf(f, &line, &cap) != 1) {
                snprintf(errbuf, errlen, "truncated sol Options values");
                free(line);
                fclose(f);
                return -1;
            }
            long optval = 0;
            if (!parse_strict_int(line, &optval)) {
                snprintf(errbuf, errlen, "non-integer sol Options value");
                free(line);
                fclose(f);
                return -1;
            }
        }
        if (read_line_buf(f, &line, &cap) != 1) {
            snprintf(errbuf, errlen, "truncated sol counts after Options");
            free(line);
            fclose(f);
            return -1;
        }
    }

    long counts[4] = {0, 0, 0, 0};
    if (!parse_strict_int(line, &counts[0])) {
        snprintf(errbuf, errlen, "invalid ncon count in sol");
        free(line);
        fclose(f);
        return -1;
    }
    for (int k = 1; k < 4; ++k) {
        if (read_line_buf(f, &line, &cap) != 1 || !parse_strict_int(line, &counts[k])) {
            snprintf(errbuf, errlen, "invalid or truncated count header in sol");
            free(line);
            fclose(f);
            return -1;
        }
    }
    long s_ncon = counts[0], s_ndual = counts[1], s_nvar = counts[2], s_nprimal = counts[3];
    if (s_ncon != expected_ncon || s_nvar != expected_nvar) {
        snprintf(errbuf, errlen,
                 "sol dimension mismatch: sol has ncon=%ld nvar=%ld, nl has ncon=%d nvar=%d",
                 s_ncon, s_nvar, expected_ncon, expected_nvar);
        free(line);
        fclose(f);
        return -1;
    }
    if (s_ndual < 0 || s_ndual > s_ncon) {
        snprintf(errbuf, errlen, "invalid ndual=%ld in sol", s_ndual);
        free(line);
        fclose(f);
        return -1;
    }
    if (s_nprimal == 0) {
        free(line);
        fclose(f);
        return 1; /* explicitly no primal solution */
    }
    if (s_nprimal != expected_nvar) {
        snprintf(errbuf, errlen,
                 "partial primal vector in sol: nprimal=%ld, expected=%d",
                 s_nprimal, expected_nvar);
        free(line);
        fclose(f);
        return -1;
    }

    /* 3. Skip dual values. */
    for (long i = 0; i < s_ndual; ++i) {
        if (read_line_buf(f, &line, &cap) != 1) {
            snprintf(errbuf, errlen, "truncated dual values in sol at index %ld", i);
            free(line);
            fclose(f);
            return -1;
        }
    }

    /* 4. Read primal values. */
    for (int j = 0; j < expected_nvar; ++j) {
        if (read_line_buf(f, &line, &cap) != 1) {
            snprintf(errbuf, errlen, "truncated primal values in sol at index %d", j);
            free(line);
            fclose(f);
            return -1;
        }
        double val = 0.0;
        if (!parse_strict_double(line, &val)) {
            snprintf(errbuf, errlen, "non-finite or malformed primal value at index %d", j);
            free(line);
            fclose(f);
            return -1;
        }
        x[j] = val;
    }

    /* 5. Require the trailing `objno` line so a file cut inside its final coordinate is rejected. */
    int saw_objno = 0;
    while ((rc = read_line_buf(f, &line, &cap)) == 1) {
        if (strncmp(line, "objno ", 6) == 0 || strcmp(line, "objno") == 0) {
            saw_objno = 1;
            break;
        }
    }
    if (rc < 0) {
        snprintf(errbuf, errlen, "out of memory reading sol trailer");
        free(line);
        fclose(f);
        return -1;
    }
    if (!saw_objno) {
        snprintf(errbuf, errlen, "truncated sol file: missing trailing objno line");
        free(line);
        fclose(f);
        return -1;
    }

    free(line);
    fclose(f);
    return 0;
}

static int read_raw_f64(const char *path, int expected_nvar, double *x,
                        char *errbuf, size_t errlen) {
    FILE *f = fopen(path, "rb");
    if (!f) {
        snprintf(errbuf, errlen, "cannot open f64 file: %s", strerror(errno));
        return -1;
    }
    if (fseek(f, 0, SEEK_END) != 0) {
        snprintf(errbuf, errlen, "cannot seek f64 file");
        fclose(f);
        return -1;
    }
    long fsize = ftell(f);
    rewind(f);
    long expected_bytes = (long)expected_nvar * (long)sizeof(double);
    if (fsize != expected_bytes) {
        snprintf(errbuf, errlen, "f64 size mismatch: got %ld bytes, expected %ld",
                 fsize, expected_bytes);
        fclose(f);
        return -1;
    }
    if (expected_nvar > 0 && fread(x, sizeof(double), (size_t)expected_nvar, f) != (size_t)expected_nvar) {
        snprintf(errbuf, errlen, "short read on f64 file");
        fclose(f);
        return -1;
    }
    fclose(f);
    for (int j = 0; j < expected_nvar; ++j) {
        if (!isfinite(x[j])) {
            snprintf(errbuf, errlen, "non-finite f64 coordinate at index %d", j);
            return -1;
        }
    }
    return 0;
}

static int is_known_harmless_suffix(int kind_mask, const char *name) {
    if (kind_mask == ASL_Sufkind_var) {
        return strcmp(name, "sosno") == 0 || strcmp(name, "ref") == 0 ||
               strcmp(name, "initial") == 0 || strcmp(name, "removable") == 0 ||
               strcmp(name, "priority") == 0 || strcmp(name, "direction") == 0;
    }
    if (kind_mask == ASL_Sufkind_con) {
        return strcmp(name, "initial") == 0 || strcmp(name, "separate") == 0 ||
               strcmp(name, "enforce") == 0 || strcmp(name, "check") == 0 ||
               strcmp(name, "propagate") == 0 || strcmp(name, "dynamic") == 0 ||
               strcmp(name, "removable") == 0 || strcmp(name, "lazy") == 0;
    }
    return 0;
}

static int eval_sos2_linear(const SosGroup *grp, const double *x, double *out_viol) {
    int m = grp->count;
    if (m <= 2) {
        *out_viol = 0.0;
        return 0;
    }
    double *pref = (double *)malloc((size_t)m * sizeof(double));
    double *suff = (double *)malloc((size_t)m * sizeof(double));
    if (!pref || !suff) {
        free(pref);
        free(suff);
        return -1;
    }
    double run = 0.0;
    for (int k = 0; k < m; ++k) {
        pref[k] = run;
        double a = fabs(x[grp->members[k].var]);
        if (a > run) run = a;
    }
    run = 0.0;
    for (int k = m - 1; k >= 0; --k) {
        suff[k] = run;
        double a = fabs(x[grp->members[k].var]);
        if (a > run) run = a;
    }
    double best = INFINITY;
    for (int p = 0; p + 1 < m; ++p) {
        double outside = fmax(pref[p], suff[p + 1]);
        if (outside < best) best = outside;
    }
    free(pref);
    free(suff);
    *out_viol = isfinite(best) ? best : 0.0;
    return 0;
}

static int eval_point(ASL *asl, const unsigned char *vtype,
                      const double *eff_lb, const double *eff_ub,
                      const SosGroup *sos_groups, int n_sos_groups,
                      double *x, double *cvals, double *gbuf,
                      int has_reported_obj, double reported_obj,
                      EvalSummary *out) {
    memset(out, 0, sizeof(*out));
    out->first_error_con = -1;
    out->worst_bound_var = -1;
    out->worst_int_var = -1;
    out->worst_cons_abs = -1;
    out->worst_cons_rel = -1;
    out->worst_cons_jac = -1;
    out->worst_sos_group = 0;
    out->obj_eval = NAN;
    out->obj_diff = NAN;

    int nv = n_var;
    int nc = n_con;

    /* 1. Variable bounds and integrality. */
    for (int j = 0; j < nv; ++j) {
        double xj = x[j];
        double lb = eff_lb[j];
        double ub = eff_ub[j];
        double v_abs = 0.0;
        double v_rel = 0.0;
        int bnd_overflow = 0;
        if (isfinite(lb) && xj < lb) {
            double d = lb - xj;
            if (!isfinite(d)) {
                bnd_overflow = 1;
            } else {
                double r = d / fmax(1.0, fabs(lb));
                if (d > v_abs) v_abs = d;
                if (r > v_rel) v_rel = r;
            }
        }
        if (isfinite(ub) && xj > ub) {
            double d = xj - ub;
            if (!isfinite(d)) {
                bnd_overflow = 1;
            } else {
                double r = d / fmax(1.0, fabs(ub));
                if (d > v_abs) v_abs = d;
                if (r > v_rel) v_rel = r;
            }
        }
        if (bnd_overflow) {
            out->eval_errors += 1;
            out->max_bound_abs = INFINITY;
            out->max_bound_rel = INFINITY;
            out->worst_bound_var = j;
        } else {
            if (v_abs > out->max_bound_abs) {
                out->max_bound_abs = v_abs;
                out->worst_bound_var = j;
            }
            if (v_rel > out->max_bound_rel) {
                out->max_bound_rel = v_rel;
            }
        }
        if (vtype[j] != 0) {
            double iv = fabs(xj - round(xj));
            if (iv > out->max_int_viol) {
                out->max_int_viol = iv;
                out->worst_int_var = j;
            }
        }
    }

    /* Pin x once for the entire evaluation pass so per-row conival/congrd calls
     * do not O(n_var)-rescan x on every row, and release via xunknown() on exit. */
    xknown(x);

    /* 2. Objective. */
    if (n_obj >= 1) {
        out->has_obj = 1;
        fint nerror = 0;
        double ov = objval(0, x, &nerror);
        if (nerror != 0 || !isfinite(ov)) {
            out->obj_error = 1;
            out->eval_errors += 1;
        } else {
            out->obj_eval = ov;
            if (has_reported_obj) {
                double diff = fabs(ov - reported_obj);
                if (!isfinite(diff)) {
                    out->obj_error = 1;
                    out->eval_errors += 1;
                } else {
                    out->has_obj_diff = 1;
                    out->obj_diff = diff;
                }
            }
        }
    } else {
        out->has_obj = 0;
        out->obj_eval = 0.0;
        if (has_reported_obj) {
            out->has_obj_diff = 1;
            out->obj_diff = fabs(reported_obj);
        }
    }

    /* 3. Constraints: fast vectorized conval first; fall back to per-row conival if any error. */
    if (nc > 0) {
        fint nerror = 0;
        conval(x, cvals, &nerror);
        int per_row = (nerror != 0);
        if (!per_row) {
            for (int i = 0; i < nc; ++i) {
                if (!isfinite(cvals[i])) {
                    per_row = 1;
                    break;
                }
            }
        }
        for (int i = 0; i < nc; ++i) {
            double ci = cvals[i];
            if (per_row) {
                fint row_err = 0;
                ci = conival(i, x, &row_err);
                if (row_err != 0 || !isfinite(ci)) {
                    out->eval_errors += 1;
                    if (out->first_error_con < 0) out->first_error_con = i;
                    continue;
                }
            }
            double cl = LUrhs[i];
            double cu = Urhsx[i];
            double v_abs = 0.0;
            double active_rhs = 0.0;
            int row_overflow = 0;
            if (isfinite(cl) && ci < cl) {
                double d = cl - ci;
                if (!isfinite(d)) {
                    row_overflow = 1;
                } else {
                    v_abs = d;
                    active_rhs = fabs(cl);
                }
            }
            if (isfinite(cu) && ci > cu) {
                double d = ci - cu;
                if (!isfinite(d)) {
                    row_overflow = 1;
                } else if (d > v_abs) {
                    v_abs = d;
                    active_rhs = fabs(cu);
                }
            }
            if (row_overflow) {
                out->eval_errors += 1;
                if (out->first_error_con < 0) out->first_error_con = i;
                continue;
            }
            if (v_abs == 0.0) continue;

            double v_rel = v_abs / fmax(1.0, active_rhs);
            double v_jac = v_rel;
            /* Compute Jacobian-scaled residual only when raw residual exceeds 1e-12. */
            if (v_abs > 1e-12) {
                fint gerr = 0;
                congrd(i, x, gbuf, &gerr);
                if (gerr == 0) {
                    double jscale = fmax(1.0, active_rhs);
                    int term_overflow = 0;
                    int k = 0;
                    for (cgrad *cg = Cgrad[i]; cg; cg = cg->next, ++k) {
                        double g = gbuf[k];
                        if (!isfinite(g)) {
                            term_overflow = 1;
                            break;
                        }
                        double term = fabs(g * x[cg->varno]);
                        if (!isfinite(term)) {
                            term_overflow = 1;
                            break;
                        }
                        if (term > jscale) jscale = term;
                    }
                    if (term_overflow) {
                        out->eval_errors += 1;
                        if (out->first_error_con < 0) out->first_error_con = i;
                        continue;
                    }
                    v_jac = v_abs / jscale;
                }
            }
            if (!isfinite(v_rel) || !isfinite(v_jac)) {
                out->eval_errors += 1;
                if (out->first_error_con < 0) out->first_error_con = i;
                continue;
            }
            if (v_abs > out->max_cons_abs) {
                out->max_cons_abs = v_abs;
                out->worst_cons_abs = i;
            }
            if (v_rel > out->max_cons_rel) {
                out->max_cons_rel = v_rel;
                out->worst_cons_rel = i;
            }
            if (v_jac > out->max_cons_jac) {
                out->max_cons_jac = v_jac;
                out->worst_cons_jac = i;
            }
        }
    }

    xunknown();

    /* 4. SOS1 / SOS2 checks. */
    for (int g = 0; g < n_sos_groups; ++g) {
        const SosGroup *grp = &sos_groups[g];
        double gviol = 0.0;
        if (grp->id > 0) {
            /* SOS1: at most 1 member nonzero -> violation is 2nd-largest |x_j|. */
            double top1 = 0.0, top2 = 0.0;
            for (int k = 0; k < grp->count; ++k) {
                double a = fabs(x[grp->members[k].var]);
                if (a >= top1) {
                    top2 = top1;
                    top1 = a;
                } else if (a > top2) {
                    top2 = a;
                }
            }
            gviol = top2;
        } else if (grp->id < 0 && grp->count > 2) {
            if (eval_sos2_linear(grp, x, &gviol) != 0) {
                return -1;
            }
        }
        if (gviol > out->max_sos_viol) {
            out->max_sos_viol = gviol;
            out->worst_sos_group = grp->id;
        }
    }
    return 0;
}

static void print_eval_json(FILE *out, const EvalSummary *e) {
    fputs("{\"eval_errors\":", out);
    fprintf(out, "%d", e->eval_errors);
    fputs(",\"obj_error\":", out);
    fputs(e->obj_error ? "true" : "false", out);
    fputs(",\"first_error_con\":", out);
    if (e->first_error_con >= 0) fprintf(out, "%d", e->first_error_con);
    else fputs("null", out);
    fputs(",\"obj_eval\":", out);
    if (e->has_obj && !e->obj_error) json_num(out, e->obj_eval);
    else if (!e->has_obj) fputs("0", out);
    else fputs("null", out);
    fputs(",\"obj_diff\":", out);
    if (e->has_obj_diff) json_num(out, e->obj_diff);
    else fputs("null", out);
    fputs(",\"max_bound_abs\":", out); json_num(out, e->max_bound_abs);
    fputs(",\"max_bound_rel\":", out); json_num(out, e->max_bound_rel);
    fputs(",\"worst_bound_var\":", out);
    if (e->worst_bound_var >= 0) fprintf(out, "%d", e->worst_bound_var);
    else fputs("null", out);
    fputs(",\"max_int_viol\":", out); json_num(out, e->max_int_viol);
    fputs(",\"worst_int_var\":", out);
    if (e->worst_int_var >= 0) fprintf(out, "%d", e->worst_int_var);
    else fputs("null", out);
    fputs(",\"max_cons_abs\":", out); json_num(out, e->max_cons_abs);
    fputs(",\"max_cons_rel\":", out); json_num(out, e->max_cons_rel);
    fputs(",\"max_cons_jac\":", out); json_num(out, e->max_cons_jac);
    fputs(",\"worst_cons_abs\":", out);
    if (e->worst_cons_abs >= 0) fprintf(out, "%d", e->worst_cons_abs);
    else fputs("null", out);
    fputs(",\"worst_cons_rel\":", out);
    if (e->worst_cons_rel >= 0) fprintf(out, "%d", e->worst_cons_rel);
    else fputs("null", out);
    fputs(",\"worst_cons_jac\":", out);
    if (e->worst_cons_jac >= 0) fprintf(out, "%d", e->worst_cons_jac);
    else fputs("null", out);
    fputs(",\"max_sos_viol\":", out); json_num(out, e->max_sos_viol);
    fputs(",\"worst_sos_group\":", out);
    if (e->worst_sos_group != 0) fprintf(out, "%d", e->worst_sos_group);
    else fputs("null", out);
    fputc('}', out);
}

static int write_f64_file(const char *path, const double *vec, int nvar) {
    FILE *f = fopen(path, "wb");
    if (!f) return -1;
    if (nvar > 0 && fwrite(vec, sizeof(double), (size_t)nvar, f) != (size_t)nvar) {
        fclose(f);
        return -1;
    }
    return fclose(f) == 0 ? 0 : -1;
}

int main(int argc, char **argv) {
    if (argc < 3) {
        fprintf(stderr,
                "Usage: %s MODEL.nl POINT_FILE [--f64] [--reported-obj VAL] "
                "[--write-raw-f64 PATH] [--write-polished-f64 PATH]\n",
                argv[0]);
        return 2;
    }
    const char *nl_path = argv[1];
    const char *sol_path = argv[2];
    const char *raw_f64_out = NULL;
    const char *polished_f64_out = NULL;
    int raw_f64 = 0;
    int has_reported_obj = 0;
    double reported_obj = 0.0;

    for (int i = 3; i < argc; ++i) {
        if (strcmp(argv[i], "--f64") == 0) {
            raw_f64 = 1;
        } else if (strcmp(argv[i], "--reported-obj") == 0 && i + 1 < argc) {
            if (!parse_strict_double(argv[++i], &reported_obj)) {
                emit_error_json("error", "invalid --reported-obj value");
                return 0;
            }
            has_reported_obj = 1;
        } else if (strcmp(argv[i], "--write-raw-f64") == 0 && i + 1 < argc) {
            raw_f64_out = argv[++i];
        } else if (strcmp(argv[i], "--write-polished-f64") == 0 && i + 1 < argc) {
            polished_f64_out = argv[++i];
        } else {
            fprintf(stderr, "Unknown argument: %s\n", argv[i]);
            return 2;
        }
    }

    ASL *asl = ASL_alloc(ASL_read_fg);
    if (!asl) {
        emit_error_json("error", "ASL_alloc failed");
        return 0;
    }
    asl->i.return_nofile_ = 1;
    asl->i.congrd_mode = 1;

    FILE *nl = jac0dim(nl_path, (fint)strlen(nl_path));
    if (!nl) {
        emit_error_json("error", "cannot open or read .nl header");
        ASL_free(&asl);
        return 0;
    }

    /* Inspect header-level unsupported features BEFORE fg_read, because fg_read
     * rejects logical constraints and CLP extensions with an error code. */
    char unsup[256] = "";
    if (n_obj > 1) {
        snprintf(unsup, sizeof(unsup), "multiple objectives (n_obj=%d)", n_obj);
    } else if (n_lcon > 0) {
        snprintf(unsup, sizeof(unsup), "logical constraints (n_lcon=%d)", n_lcon);
    } else if (n_cc > 0) {
        snprintf(unsup, sizeof(unsup), "complementarity constraints (n_cc=%d)", n_cc);
    } else if (plterms > 0) {
        snprintf(unsup, sizeof(unsup), "piecewise-linear terms (plterms=%d)", plterms);
    } else if (lnc > 0 || nlnc > 0) {
        snprintf(unsup, sizeof(unsup), "network constraints (lnc=%d, nlnc=%d)", lnc, nlnc);
    }
    if (unsup[0]) {
        fclose(nl);
        emit_error_json("unsupported", unsup);
        ASL_free(&asl);
        return 0;
    }

    int read_flags = ASL_return_read_err | ASL_keep_all_suffixes | ASL_sep_U_arrays;
    int rerr = fg_read(nl, read_flags);
    if (rerr != 0) {
        char msg[128];
        if (rerr == ASL_readerr_unavail || rerr == ASL_readerr_CLP) {
            snprintf(msg, sizeof(msg), "unsupported ASL construct (fg_read code %d)", rerr);
            emit_error_json("unsupported", msg);
        } else {
            snprintf(msg, sizeof(msg), "ASL fg_read failed with code %d", rerr);
            emit_error_json("error", msg);
        }
        ASL_free(&asl);
        return 0;
    }

    for (int k = 0; k < 4 && !unsup[0]; ++k) {
        for (SufDesc *sd = asl->i.suffixes[k]; sd; sd = sd->next) {
            if ((sd->kind & ASL_Sufkind_input) && !is_known_harmless_suffix(k, sd->sufname)) {
                snprintf(unsup, sizeof(unsup), "unsupported suffix kind=%d name=%s", k, sd->sufname);
                break;
            }
        }
    }

    SosGroup *sos_groups = NULL;
    int n_sos_groups = 0;
    int sos_cap = 0;
    unsigned char *vtype = NULL;
    double *eff_lb = NULL;
    double *eff_ub = NULL;
    double *x = NULL;
    double *x_pol = NULL;
    double *cvals = NULL;
    double *gbuf = NULL;

    /* Parse SOS1/SOS2 groups from sosno/ref variable suffixes. */
    if (!unsup[0]) {
        SufDesc *sd_sosno = find_var_suffix(asl, "sosno");
        SufDesc *sd_ref = find_var_suffix(asl, "ref");
        if (sd_sosno) {
            int sos_real = (sd_sosno->kind & ASL_Sufkind_real) != 0;
            int ref_present = sd_ref != NULL;
            int ref_real = ref_present && ((sd_ref->kind & ASL_Sufkind_real) != 0);
            int need_ref = 0;
            for (int j = 0; j < n_var; ++j) {
                double raw_id = sos_real ? sd_sosno->u.r[j] : (double)sd_sosno->u.i[j];
                if (!isfinite(raw_id) || raw_id != trunc(raw_id) || fabs(raw_id) > 2147483647.0) {
                    snprintf(unsup, sizeof(unsup), "non-integral or out-of-range sosno at var %d", j);
                    break;
                }
                int gid = (int)raw_id;
                if (gid == 0) continue;
                if (gid < 0) need_ref = 1;
                double w = 0.0;
                if (ref_present) {
                    w = ref_real ? sd_ref->u.r[j] : (double)sd_ref->u.i[j];
                    if (gid < 0 && !isfinite(w)) {
                        snprintf(unsup, sizeof(unsup), "non-finite SOS2 ref weight at var %d", j);
                        break;
                    }
                }
                int idx = -1;
                for (int g = 0; g < n_sos_groups; ++g) {
                    if (sos_groups[g].id == gid) { idx = g; break; }
                }
                if (idx < 0) {
                    if (n_sos_groups == sos_cap) {
                        int ncap = sos_cap ? sos_cap * 2 : 8;
                        SosGroup *ng = (SosGroup *)realloc(sos_groups, (size_t)ncap * sizeof(SosGroup));
                        if (!ng) {
                            emit_error_json("error", "out of memory allocating SOS groups");
                            goto cleanup;
                        }
                        sos_groups = ng;
                        sos_cap = ncap;
                    }
                    idx = n_sos_groups++;
                    sos_groups[idx].id = gid;
                    sos_groups[idx].count = 0;
                    sos_groups[idx].cap = 0;
                    sos_groups[idx].members = NULL;
                }
                SosGroup *grp = &sos_groups[idx];
                if (grp->count == grp->cap) {
                    int ncap = grp->cap ? grp->cap * 2 : 8;
                    SosMember *nm = (SosMember *)realloc(grp->members, (size_t)ncap * sizeof(SosMember));
                    if (!nm) {
                        emit_error_json("error", "out of memory allocating SOS members");
                        goto cleanup;
                    }
                    grp->members = nm;
                    grp->cap = ncap;
                }
                grp->members[grp->count].var = j;
                grp->members[grp->count].ref = w;
                grp->count++;
            }
            if (!unsup[0] && need_ref && !ref_present) {
                snprintf(unsup, sizeof(unsup), "SOS2 sosno without ref weights");
            }
            for (int g = 0; g < n_sos_groups && !unsup[0]; ++g) {
                if (sos_groups[g].id < 0 && sos_groups[g].count > 1) {
                    qsort(sos_groups[g].members, (size_t)sos_groups[g].count,
                          sizeof(SosMember), cmp_sos_member);
                    for (int k = 0; k + 1 < sos_groups[g].count; ++k) {
                        if (sos_groups[g].members[k].ref == sos_groups[g].members[k + 1].ref) {
                            snprintf(unsup, sizeof(unsup),
                                     "SOS2 group %d has tied ref weights", sos_groups[g].id);
                            break;
                        }
                    }
                }
            }
        }
    }

    if (unsup[0]) {
        emit_error_json("unsupported", unsup);
        goto cleanup;
    }

    size_t nv_alloc = (size_t)(n_var > 0 ? n_var : 1);
    size_t nc_alloc = (size_t)(n_con > 0 ? n_con : 1);
    vtype = (unsigned char *)calloc(nv_alloc, 1);
    eff_lb = (double *)malloc(nv_alloc * sizeof(double));
    eff_ub = (double *)malloc(nv_alloc * sizeof(double));
    x = (double *)calloc(nv_alloc, sizeof(double));
    x_pol = (double *)calloc(nv_alloc, sizeof(double));
    cvals = (double *)calloc(nc_alloc, sizeof(double));

    int max_row_nnz = 1;
    for (int i = 0; i < n_con; ++i) {
        int nnz = 0;
        for (cgrad *cg = Cgrad[i]; cg; cg = cg->next) ++nnz;
        if (nnz > max_row_nnz) max_row_nnz = nnz;
    }
    gbuf = (double *)calloc((size_t)max_row_nnz, sizeof(double));

    if (!vtype || !eff_lb || !eff_ub || !x || !x_pol || !cvals || !gbuf) {
        emit_error_json("error", "out of memory allocating evaluation buffers");
        goto cleanup;
    }

    /* Classify variables per AMPL .nl ordering (Table 1 of Hooking Your Solver to AMPL). */
    int n_int_total = 0, n_bin_total = 0;
    for (int j = 0; j < n_var; ++j) {
        unsigned char t = 0; /* 0=cont, 1=int, 2=linear binary */
        if (j < nlvb - nlvbi) t = 0;
        else if (j < nlvb) t = 1;
        else if (j < nlvc - nlvci) t = 0;
        else if (j < nlvc) t = 1;
        else if (j < nlvo - nlvoi) t = 0;
        else if (j < nlvo) t = 1;
        else if (j < n_var - nbv - niv) t = 0;
        else if (j < n_var - niv) t = 2;
        else t = 1;
        vtype[j] = t;

        double lb = LUv[j];
        double ub = Uvx[j];
        if (t == 2) {
            if (!isfinite(lb) || lb < 0.0) lb = 0.0;
            if (!isfinite(ub) || ub > 1.0) ub = 1.0;
            n_bin_total++;
        } else if (t == 1) {
            n_int_total++;
        }
        eff_lb[j] = lb;
        eff_ub[j] = ub;
    }

    char errbuf[256] = "";
    int sol_rc = raw_f64
        ? read_raw_f64(sol_path, n_var, x, errbuf, sizeof(errbuf))
        : read_ampl_sol(sol_path, n_con, n_var, x, errbuf, sizeof(errbuf));

    if (sol_rc == 1) {
        emit_error_json("missing_primal", "sol file contains no primal vector");
    } else if (sol_rc != 0) {
        emit_error_json("sol_error", errbuf);
    } else {
        EvalSummary raw_eval, pol_eval;
        if (eval_point(asl, vtype, eff_lb, eff_ub, sos_groups, n_sos_groups,
                       x, cvals, gbuf, has_reported_obj, reported_obj, &raw_eval) != 0) {
            emit_error_json("error", "out of memory during raw evaluation");
            goto cleanup;
        }

        /* MINLPLib-style polishing: round integer/binary vars, clamp to finite bounds. */
        for (int j = 0; j < n_var; ++j) {
            double v = x[j];
            double lb = eff_lb[j];
            double ub = eff_ub[j];
            if (vtype[j] != 0) {
                v = round(v);
                double ilb = isfinite(lb) ? ceil(lb) : lb;
                double iub = isfinite(ub) ? floor(ub) : ub;
                if (!isfinite(ilb) || !isfinite(iub) || ilb <= iub) {
                    lb = ilb;
                    ub = iub;
                }
            }
            if (isfinite(lb) && v < lb) v = lb;
            if (isfinite(ub) && v > ub) v = ub;
            if (v == 0.0) v = 0.0;
            x_pol[j] = v;
        }
        if (eval_point(asl, vtype, eff_lb, eff_ub, sos_groups, n_sos_groups,
                       x_pol, cvals, gbuf, has_reported_obj, reported_obj, &pol_eval) != 0) {
            emit_error_json("error", "out of memory during polished evaluation");
            goto cleanup;
        }

        if (raw_f64_out && write_f64_file(raw_f64_out, x, n_var) != 0) {
            emit_error_json("error", "failed writing raw f64 vector");
            goto cleanup;
        }
        if (polished_f64_out && write_f64_file(polished_f64_out, x_pol, n_var) != 0) {
            emit_error_json("error", "failed writing polished f64 vector");
            goto cleanup;
        }

        const char *sense = (n_obj >= 1 && objtype[0] != 0) ? "max" : "min";
        fputs("{\"status\":\"ok\"", stdout);
        fprintf(stdout, ",\"n_var\":%d,\"n_con\":%d,\"n_obj\":%d,\"objsense\":\"%s\"",
                n_var, n_con, n_obj, sense);
        fprintf(stdout, ",\"n_int\":%d,\"n_bin\":%d,\"n_sos\":%d",
                n_int_total, n_bin_total, n_sos_groups);
        fputs(",\"raw\":", stdout);
        print_eval_json(stdout, &raw_eval);
        fputs(",\"polished\":", stdout);
        print_eval_json(stdout, &pol_eval);
        fputs("}\n", stdout);
    }

cleanup:
    for (int g = 0; g < n_sos_groups; ++g) free(sos_groups[g].members);
    free(sos_groups);
    free(gbuf);
    free(cvals);
    free(x_pol);
    free(x);
    free(eff_ub);
    free(eff_lb);
    free(vtype);
    ASL_free(&asl);
    return 0;
}
