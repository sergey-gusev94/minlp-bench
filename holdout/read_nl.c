/* Parse pairs of source and generated models with the same ASL reader as
   tools/nl_check.c. No solver, primal point or objective evaluation is needed. */
#include <stdio.h>
#include <string.h>
#include "asl.h"

int main(int argc, char **argv) {
    if (argc < 3 || argc % 2 == 0) {
        fprintf(stderr, "usage: read_nl SOURCE.nl GENERATED.nl [SOURCE.nl GENERATED.nl ...]\n");
        return 2;
    }
    for (int i = 1; i < argc; ++i) {
        ASL *asl = ASL_alloc(ASL_read_fg);
        return_nofile = 1;
        FILE *nl = jac0dim(argv[i], (fint)strlen(argv[i]));
        if (!nl) {
            fprintf(stderr, "%s: cannot read NL header\n", argv[i]);
            return 1;
        }
        int err = fg_read(nl, ASL_return_read_err | ASL_keep_all_suffixes | ASL_sep_U_arrays);
        if (err) {
            fprintf(stderr, "%s: ASL fg_read failed (code %d)\n", argv[i], err);
            return 1;
        }
        /* Count actual entries too. A file truncated between records can
           still have a valid header and end cleanly at the ASL reader. */
        int jac = 0, grad = 0;
        for (int j = 0; j < n_con; ++j)
            for (cgrad *c = Cgrad[j]; c; c = c->next)
                ++jac;
        for (int j = 0; j < n_obj; ++j)
            for (ograd *o = Ograd[j]; o; o = o->next)
                ++grad;
        if (jac != nzc || grad != nzo) {
            fprintf(stderr, "%s: expected %d Jacobian and %d gradient entries, found %d and %d\n",
                    argv[i], nzc, nzo, jac, grad);
            return 1;
        }
        int shape[] = {n_var, n_con, n_obj, n_eqn, nranges, nlc, nlo, nlvb, nlvc, nlvo,
                       nbv, niv, nlvbi, nlvci, nlvoi, nzc, nzo, n_obj ? objtype[0] : -1};
        static int source[sizeof shape / sizeof shape[0]];
        if (i % 2)
            memcpy(source, shape, sizeof shape);
        else if (memcmp(source, shape, sizeof shape)) {
            fprintf(stderr, "%s: model dimensions or objective sense differ from %s\n",
                    argv[i], argv[i-1]);
            return 1;
        }
        ASL_free(&asl);
    }
    printf("ASL read %d matching model pairs\n", (argc - 1) / 2);
    return 0;
}
