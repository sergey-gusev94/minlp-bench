"""Bounded raw text-NL capability and exact model-equivalence boundaries.

The ordinary importer still interprets expressions. This boundary consumes the
entire supported record grammar first, so omitted NL semantics cannot silently
authorize a replacement. A capability receipt proves neither exact import
equivalence nor a model class/theorem; the optional exact checker is separate.
No model construction, solver selection or default activation occurs here.
"""
from collections import Counter
from dataclasses import dataclass, fields, replace
from fractions import Fraction
import hashlib
import math
import os
from pathlib import Path
import stat
import time


class Refusal(ValueError):
    """No replacement/proof authority: unsupported, malformed, changed or late."""


MAX_BYTES = 2 << 20
MAX_LINES = 100_000
MAX_TOKENS = 200_000
MAX_TOKEN_BYTES = 256
MAX_LINE_BYTES = 16_384
MAX_PATH_BYTES = 4096
MAX_COLUMNS = 4096
MAX_ROWS = 4096
MAX_ENTRIES = 65_536
MAX_DEPTH = 256
MAX_EQUIVALENCE_NODES = 65_536
MAX_EQUIVALENCE_WORK = 200_000
MAX_RATIONAL_BITS = 8192
MAX_EXPANDED_ROWS = 8192


@dataclass(frozen=True)
class Capabilities:
    affine_rows: bool = False
    logarithms: bool = False
    exponentials: bool = False
    powers: bool = False


@dataclass(frozen=True)
class FileReceipt:
    path: str
    resolved_path: str
    device: int
    inode: int
    data: bytes
    sha256: str


@dataclass(frozen=True)
class SourceReceipt:
    capabilities: Capabilities
    nl: FileReceipt
    col: FileReceipt
    header: tuple
    columns: tuple
    record_counts: tuple
    objective_opcodes: tuple


class _Budget:
    def __init__(self, deadline):
        if type(deadline) not in (int, float):
            raise Refusal("finite absolute perf_counter deadline required")
        try:
            finite = math.isfinite(deadline)
        except OverflowError:
            finite = False
        if not finite:
            raise Refusal("finite absolute perf_counter deadline required")
        self.deadline = deadline
        self.bytes = self.lines = self.tokens = self.entries = 0
        self.check()

    def check(self):
        if time.perf_counter() >= self.deadline:
            raise Refusal("source admission deadline exhausted")

    def entry(self, count):
        self.check()
        self.entries += count
        if self.entries > MAX_ENTRIES:
            raise Refusal("source entry count exhausted")


def _path(path):
    if type(path) is not str and not isinstance(path, Path):
        raise Refusal("local NL path required")
    if len(os.fspath(path)) > MAX_PATH_BYTES:
        raise Refusal("source path limit")
    path = Path(path)
    if ".." in path.parts:
        raise Refusal("parent path components unsupported")
    path = path.absolute()
    if len(os.fsencode(path)) > MAX_PATH_BYTES:
        raise Refusal("source path limit")
    return path


def _stamp(value):
    return (value.st_dev, value.st_ino, value.st_size,
            value.st_mtime_ns, value.st_ctime_ns)


def _read(path, budget):
    budget.check()
    resolved = path.resolve(strict=True)
    if len(os.fsencode(resolved)) > MAX_PATH_BYTES:
        raise Refusal("resolved source path limit")
    # Nonblocking open prevents a FIFO path from blocking before fstat can refuse.
    fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_CLOEXEC)
    try:
        before = os.fstat(fd)
        if not stat.S_ISREG(before.st_mode):
            raise Refusal("regular source files required")
        remaining = MAX_BYTES - budget.bytes
        if before.st_size > remaining:
            raise Refusal("source byte limit")
        chunks = []
        size = 0
        while True:
            budget.check()
            chunk = os.read(fd, min(65_536, remaining - size + 1))
            if not chunk:
                break
            chunks.append(chunk)
            size += len(chunk)
            if size > remaining:
                raise Refusal("source byte limit")
        after = os.fstat(fd)
        budget.check()
        if (_stamp(before) != _stamp(after) or size != after.st_size
                or _stamp(after) != _stamp(path.stat())
                or resolved != path.resolve(strict=True)):
            raise Refusal("source changed during capture")
    finally:
        os.close(fd)
    data = b"".join(chunks)
    budget.bytes += size
    budget.check()
    return FileReceipt(str(path), str(resolved), after.st_dev, after.st_ino,
                       data, hashlib.sha256(data).hexdigest())


def _lines(data, budget, *, comments):
    # Restrict line endings/space to the ASCII reader grammar, not str.splitlines'
    # broader Unicode/control-character notion of a record boundary.
    try:
        content = data.decode("ascii")
    except UnicodeDecodeError as exc:
        raise Refusal("ASCII text source required") from exc
    result = []
    physical_lines = content.split("\n")
    if physical_lines[-1] == "":
        physical_lines.pop()  # a single terminating newline is not a record
    for line in physical_lines:
        budget.check()
        budget.lines += 1
        if budget.lines > MAX_LINES or len(line) > MAX_LINE_BYTES:
            raise Refusal("source line limit")
        if line.endswith("\r"):
            line = line[:-1]
        if any((ord(c) < 32 and c != "\t") or ord(c) == 127 for c in line):
            raise Refusal("unsupported source control character")
        if comments:
            # The pinned reader consumes physical payload lines directly. It
            # does not strip comments from expression/count tokens. Keep only
            # the emitted header comments; never silently shift record lines.
            if len(result) >= 10 and "#" in line:
                raise Refusal("body comments outside supported raw reader scope")
            line = line.partition("#")[0]
        tokens = tuple(line.split())
        budget.tokens += len(tokens)
        if budget.tokens > MAX_TOKENS or any(len(t) > MAX_TOKEN_BYTES for t in tokens):
            raise Refusal("source token limit")
        if comments:
            if not tokens:
                raise Refusal("blank source record outside supported reader scope")
            result.append(tokens)
        else:
            result.append(line)
    return result


def _uint(token):
    if not token or not token.isascii() or not token.isdigit():
        raise Refusal("unsigned decimal integer required")
    return int(token)


def _number(token):
    # Match the existing reader's finite decimal binary64 constants. Python's
    # float additionally accepts underscores; those are deliberately excluded.
    if not token or any(c not in "+-0123456789.eE" for c in token):
        raise Refusal("finite decimal binary64 number required")
    try:
        number = float(token)
    except (ValueError, OverflowError) as exc:
        raise Refusal("finite decimal binary64 number required") from exc
    if not math.isfinite(number):
        raise Refusal("finite decimal binary64 number required")
    return number


class _Audit:
    """Record consumer, deliberately not an expression/model importer.

    Grammar follows the pinned Discopt nl_parser.rs / nl_writer.rs. Its permissive
    defaults and skipped records are unsuitable as this rejection boundary.
    No expression is evaluated, simplified, translated or stored as a model.
    """
    def __init__(self, data, capabilities, budget):
        self.budget = budget
        self.capabilities = capabilities
        self.lines = _lines(data, budget, comments=True)
        self.pos = 0
        self.counts = Counter()

    def take(self):
        self.budget.check()
        if self.pos == len(self.lines):
            raise Refusal("truncated NL record")
        line = self.lines[self.pos]
        self.pos += 1
        return line

    def header(self):
        first = self.take()
        if first not in (("g3", "0", "1", "0"), ("g3", "1", "1", "0")):
            raise Refusal("unsupported NL encoding/options")
        h = tuple(tuple(_uint(t) for t in self.take()) for _ in range(9))
        widths = ({5, 6}, {2}, {2}, {3}, {4, 5}, {5}, {2}, {2}, {5})
        if any(len(row) not in width for row, width in zip(h, widths)):
            raise Refusal("unsupported NL header width")
        n, m, objectives, ranges, equalities = h[0][:5]
        if (not 1 <= n <= MAX_COLUMNS or m > MAX_ROWS or objectives != 1
                or ranges + equalities > m or any(h[0][5:])
                or h[1][0] != 0 or h[1][1] not in (0, 1)
                or h[2] != (0, 0) or h[3][0] or h[3][2]
                or h[3][1] > n or h[4][:4] != (0, 0, 0, 1)
                or any(h[4][4:]) or h[8] != (0, 0, 0, 0, 0)
                or max(h[7]) > MAX_TOKEN_BYTES):
            raise Refusal("unsupported NL header semantics")
        nb, ni, both, cons, objs = h[5]
        if (both or cons or objs > h[3][1]
                or nb + ni > n - h[3][1]
                or h[6][0] > MAX_ENTRIES or h[6][1] > n
                or (not h[1][1] and h[3][1])):
            raise Refusal("inconsistent NL header counts")
        if m and not self.capabilities.affine_rows:
            raise Refusal("affine source rows not enabled")
        self.n, self.m, self.h = n, m, h
        return h

    def expression(self):
        # A stack of pending node depths consumes every child without recursion,
        # so zero multipliers/powers never hide an unsupported operand.
        pending = [0]
        references, opcodes = set(), set()
        first = self.pos
        while pending:
            depth = pending.pop()
            if depth > MAX_DEPTH:
                raise Refusal("source expression depth limit")
            line = self.take()
            if len(line) != 1:
                raise Refusal("malformed expression record")
            token = line[0]
            code, rest = token[:1], token[1:]
            if code == "n":
                _number(rest)
            elif code == "v":
                index = _uint(rest)
                if index >= self.n:
                    raise Refusal("non-original expression column")
                references.add(index)
            elif code == "o":
                opcode = _uint(rest)
                opcodes.add(opcode)
                if opcode in (0, 1, 2, 3):
                    arity = 2
                elif opcode == 16:
                    arity = 1
                elif opcode == 5 and self.capabilities.powers:
                    arity = 2
                elif opcode == 43 and self.capabilities.logarithms:
                    arity = 1
                elif opcode == 44 and self.capabilities.exponentials:
                    arity = 1
                elif opcode == 54:
                    count = self.take()
                    if len(count) != 1:
                        raise Refusal("malformed sum-list count")
                    arity = _uint(count[0])
                    if not 3 <= arity <= MAX_TOKENS:
                        raise Refusal("unsupported sum-list count")
                else:
                    raise Refusal("unsupported objective opcode")
                if len(pending) + arity > MAX_TOKENS:
                    raise Refusal("source expression work limit")
                pending.extend([depth + 1] * arity)
            else:
                raise Refusal("unsupported expression record")
        return references, opcodes, self.pos - first

    def bounds(self, count):
        kinds, values = [], []
        for _ in range(count):
            line = self.take()
            kind = _uint(line[0])
            width = {0: 3, 1: 2, 2: 2, 3: 1, 4: 2}.get(kind)
            if width is None or len(line) != width:
                raise Refusal("unsupported bound/complementarity record")
            numbers = tuple(_number(t) for t in line[1:])
            if kind == 0 and numbers[0] > numbers[1]:
                raise Refusal("reversed source bounds")
            kinds.append(kind)
            values.append(numbers)
        return kinds, values

    def entries(self, count):
        self.budget.entry(count)
        indices = []
        values = []
        for _ in range(count):
            line = self.take()
            if len(line) != 2:
                raise Refusal("malformed sparse source entry")
            index = _uint(line[0])
            value = _number(line[1])
            if index >= self.n or (indices and index <= indices[-1]):
                raise Refusal("sparse columns must be distinct ordered original indices")
            indices.append(index)
            values.append((index, value))
        self.last_entries = tuple(values)
        return indices

    def audit(self):
        h = self.header()
        seen = set()
        j_columns = Counter()
        jacobian = gradient = 0
        cumulative = None
        self.matrix, self.gradient = {}, ()
        self.row_bounds = ([], [])
        objective_refs, objective_ops, gradient_indices = set(), set(), set()
        while self.pos < len(self.lines):
            line = self.take()
            token = line[0]
            code = token[0]
            if code not in ("b", "r", "C", "O", "x", "k", "J", "G"):
                raise Refusal("unsupported NL record: " + code)
            self.counts[code] += 1
            index = None
            if code in ("C", "O", "J", "G"):
                index = _uint(token[1:])
                limit = self.m if code in ("C", "J") else 1
                if index >= limit:
                    raise Refusal("source record index outside header")
            key = (code, index)
            if key in seen:
                raise Refusal("duplicate NL source record")
            seen.add(key)
            if code in ("b", "r"):
                if line != (code,):
                    raise Refusal("malformed source bounds marker")
                kinds, values = self.bounds(self.n if code == "b" else self.m)
                if code == "r":
                    self.row_bounds = kinds, values
                    if not self.m or kinds.count(0) != h[0][3] or kinds.count(4) != h[0][4]:
                        raise Refusal("row-bound/header count mismatch")
                else:
                    self.variable_bounds = kinds, values
                    # Linear binaries occupy the declared tail block before
                    # linear integers. Nonlinear discrete columns are integer.
                    nb, ni = h[5][:2]
                    for i in range(self.n - nb - ni, self.n - ni):
                        if not ((kinds[i] == 0 and 0 <= values[i][0] <= values[i][1] <= 1)
                                or (kinds[i] == 4 and values[i][0] in (0, 1))):
                            raise Refusal("binary header requires explicit binary bounds")
            elif code == "C":
                if len(line) != 1 or self.take() != ("n0",):
                    raise Refusal("only zero nonlinear bodies of affine rows supported")
            elif code == "O":
                if len(line) != 2 or line[1] not in ("0", "1"):
                    raise Refusal("unsupported objective sense/record")
                self.objective_sense = "minimize" if line[1] == "0" else "maximize"
                first = self.pos
                objective_refs, objective_ops, _ = self.expression()
                self.objective_lines = tuple(self.lines[first:self.pos])
            elif code in ("x", "k"):
                if len(line) != 1:
                    raise Refusal("malformed source count marker")
                count = _uint(token[1:])
                if code == "x":
                    if count > self.n:
                        raise Refusal("source start count exceeds columns")
                    self.entries(count)
                else:
                    if count != self.n - 1:
                        raise Refusal("Jacobian column count/header mismatch")
                    cumulative = []
                    for _ in range(count):
                        item = self.take()
                        if len(item) != 1:
                            raise Refusal("malformed Jacobian cumulative count")
                        value = _uint(item[0])
                        if value > MAX_ENTRIES:
                            raise Refusal("Jacobian cumulative count limit")
                        cumulative.append(value)
            else:  # J/G sparse coefficient entries, including structural zeros
                if len(line) != 2:
                    raise Refusal("malformed Jacobian/gradient record")
                count = _uint(line[1])
                if count > self.n:
                    raise Refusal("sparse source count exceeds columns")
                indices = self.entries(count)
                if code == "J":
                    jacobian += count
                    j_columns.update(indices)
                    self.matrix[index] = self.last_entries
                else:
                    gradient += count
                    gradient_indices.update(indices)
                    self.gradient = self.last_entries
        self.budget.check()
        if (("b", None) not in seen or ("O", 0) not in seen
                or (self.m and ("r", None) not in seen)
                or (jacobian, gradient) != h[6]):
            raise Refusal("missing source records or sparsity/header mismatch")
        if objective_refs != set(range(h[3][1])):
            raise Refusal("objective column prefix/header mismatch")
        if not objective_refs <= gradient_indices:
            raise Refusal("objective dependency missing from gradient sparsity")
        if not h[1][1] and (objective_refs or objective_ops):
            raise Refusal("nonlinear objective/header mismatch")
        if cumulative is not None:
            total = 0
            for i, value in enumerate(cumulative):
                total += j_columns[i]
                if value != total:
                    raise Refusal("Jacobian cumulative counts mismatch")
        return h, tuple(sorted(self.counts.items())), tuple(sorted(objective_ops))


def _admit(path, capabilities, budget):
    if type(capabilities) is not Capabilities or any(
            type(getattr(capabilities, f.name)) is not bool for f in fields(Capabilities)):
        raise Refusal("explicit immutable boolean source capabilities required")
    path = _path(path)
    if path.suffix != ".nl":
        raise Refusal("same-stem .nl/.col pair required")
    nl = _read(path, budget)
    col = _read(path.with_suffix(".col"), budget)
    header, counts, opcodes = _Audit(nl.data, capabilities, budget).audit()
    columns = tuple(_lines(col.data, budget, comments=False))
    if (len(columns) != header[0][0] or len(set(columns)) != len(columns)
            or any(not name or len(name) > MAX_TOKEN_BYTES or name != name.strip()
                   or any(c.isspace() for c in name) for name in columns)):
        raise Refusal("complete distinct bounded original column names required")
    budget.check()
    return SourceReceipt(capabilities, nl, col, header, columns, counts, opcodes)


def admit_source(path, *, capabilities, deadline):
    """Capture exact raw capability scope before importing/replacing a model.

    On Refusal the caller must retain the ordinary original input. This function
    neither imports project modules nor writes source/native state.
    """
    try:
        return _admit(path, capabilities, _Budget(deadline))
    except Refusal:
        raise
    except (OSError, RuntimeError, UnicodeError, ValueError) as exc:
        raise Refusal("source file/path capture failed: " + str(exc)) from exc


def revalidate_source(receipt, *, deadline):
    """Reaudit both exact files and path identities immediately before publication.

    Returns the original immutable receipt; any mismatch explicitly refuses. The
    owning lifecycle must also check imported/native model identity separately.
    """
    if type(receipt) is not SourceReceipt or type(receipt.nl) is not FileReceipt:
        raise Refusal("source capability receipt required")
    current = admit_source(receipt.nl.path, capabilities=receipt.capabilities,
                           deadline=deadline)
    if current != receipt:
        raise Refusal("source bytes/path identity changed after admission")
    _Budget(deadline).check()
    return receipt


@dataclass(frozen=True)
class OrdinalMapping:
    """Verified original ordinal -> actual owned model-variable position.

    Identities belong to the checked live model lifecycle, not a portable token.
    Source labels are output metadata and never inferred from internal spelling.
    """
    model_identity: int
    original_columns: tuple
    original_to_model: tuple
    model_columns: tuple
    variable_identities: tuple


@dataclass(frozen=True)
class ExactSource:
    """Exact real model in the supported grammar, separate from capability.

    Node roots refer to the immutable topologically ordered ``nodes`` table.
    Nonlinear nodes retain their operands and therefore their domain restrictions.
    This is a mathematical representation, not a solver/importer instance.
    """
    columns: tuple
    domains: tuple
    sense: str
    nodes: tuple
    objective: int
    rows: tuple
    mapping: OrdinalMapping | None = None


class _Canonical:
    """Bounded exact affine arithmetic and conservative nonlinear identity.

    All nodes share one interner across raw and imported capture. Equal root
    indices consequently mean exact supported expression identity, including
    domains, without hashes or approximate numerical comparisons.
    """
    def __init__(self, deadline):
        self.budget = _Budget(deadline)
        self.work = 0
        self.nodes, self.interned = [], {}

    def step(self, count=1):
        self.budget.check()
        self.work += count
        if self.work > MAX_EQUIVALENCE_WORK:
            raise Refusal("exact equivalence work limit")

    def q(self, value):
        self.step()
        value = Fraction(value)
        if max(value.numerator.bit_length(), value.denominator.bit_length()) > MAX_RATIONAL_BITS:
            raise Refusal("exact equivalence rational size limit")
        return value

    def intern(self, key):
        self.step()
        existing = self.interned.get(key)
        if existing is not None:
            return existing
        if len(self.nodes) >= MAX_EQUIVALENCE_NODES:
            raise Refusal("exact equivalence node limit")
        index = len(self.nodes)
        self.nodes.append(key)
        self.interned[key] = index
        return index

    def affine(self, constant=0, terms=()):
        coefficients = {}
        for column, value in terms:
            self.step()
            coefficients[column] = self.q(coefficients.get(column, 0) + self.q(value))
        ordered = tuple((i, coefficients[i]) for i in sorted(coefficients) if coefficients[i])
        self.step(len(coefficients) * max(1, len(coefficients).bit_length()))
        return self.intern(("affine", self.q(constant), ordered))

    def add(self, children):
        constant, terms, nonlinear = Fraction(0), [], []
        pending = list(children)
        while pending:
            self.step()
            index = pending.pop()
            node = self.nodes[index]
            if node[0] == "affine":
                constant = self.q(constant + node[1])
                self.step(len(node[2]))
                terms.extend(node[2])
            elif node[0] == "sum":
                self.step(len(node[1]))
                pending.extend(node[1])
            else:
                nonlinear.append(index)
        affine = self.affine(constant, terms)
        if not nonlinear:
            return affine
        if self.nodes[affine][1] or self.nodes[affine][2]:
            nonlinear.append(affine)
        if len(nonlinear) == 1:
            return nonlinear[0]
        self.step(len(nonlinear) * max(1, len(nonlinear).bit_length()))
        return self.intern(("sum", tuple(sorted(nonlinear))))

    def neg(self, child):
        node = self.nodes[child]
        if node[0] == "affine":
            return self.affine(-node[1], ((i, -v) for i, v in node[2]))
        # No nonlinear cancellation: -(log(x)) retains the log's domain.
        return self.intern(("neg", child))

    def comparison_row(self, sense, root):
        """Orient an affine inequality for comparison, preserving raw row data."""
        self.step()
        if self.nodes[root][0] != "affine" or sense not in ("<=", ">=", "=="):
            raise Refusal("ordinary exact affine comparison row required")
        if sense == ">=":
            return "<=", self.neg(root)
        return sense, root

    def binary(self, operation, left, right):
        self.step()
        if operation == "+":
            return self.add((left, right))
        if operation == "-":
            return self.add((left, self.neg(right)))
        a, b = self.nodes[left], self.nodes[right]
        # Only affine arithmetic with a domain-free nonzero divisor is folded.
        # Powers, 0*nonlinear and nonlinear/constant remain explicit nodes.
        if a[0] == b[0] == "affine":
            if operation == "*" and (not a[2] or not b[2]):
                constant, other = (a[1], b) if not a[2] else (b[1], a)
                return self.affine(self.q(constant * other[1]),
                    ((i, self.q(constant * v)) for i, v in other[2]))
            if operation == "/" and not b[2] and b[1]:
                return self.affine(self.q(a[1] / b[1]),
                    ((i, self.q(v / b[1])) for i, v in a[2]))
        tag = {"*": "mul", "/": "div", "**": "pow"}.get(operation)
        if tag is None:
            raise Refusal("unsupported exact binary operator")
        return self.intern((tag, left, right))


def _ordinary_bound(kind, numbers, canonical):
    values = tuple(canonical.q(v) for v in numbers)
    if kind == 0:
        return values
    if kind == 1:
        return None, values[0]
    if kind == 2:
        return values[0], None
    if kind == 3:
        return None, None
    return values[0], values[0]


def _raw_expression(lines, canonical):
    position = 0

    def visit(depth):
        nonlocal position
        canonical.step()
        if depth > MAX_DEPTH or position >= len(lines):
            raise Refusal("exact raw expression depth/truncation")
        token = lines[position][0]
        position += 1
        kind, value = token[0], token[1:]
        if kind == "n":
            return canonical.affine(canonical.q(_number(value)))
        if kind == "v":
            return canonical.affine(terms=((_uint(value), Fraction(1)),))
        opcode = _uint(value)
        if opcode == 54:
            count = _uint(lines[position][0])
            position += 1
            return canonical.add(tuple(visit(depth + 1) for _ in range(count)))
        child = visit(depth + 1)
        if opcode == 16:
            return canonical.neg(child)
        if opcode in (43, 44):
            return canonical.intern(("log" if opcode == 43 else "exp", child))
        right = visit(depth + 1)
        return canonical.binary({0: "+", 1: "-", 2: "*", 3: "/", 5: "**"}[opcode],
                                child, right)

    root = visit(0)
    if position != len(lines):
        raise Refusal("unconsumed exact raw expression")
    return root


def _exact_source(receipt, canonical):
    revalidate_source(receipt, deadline=canonical.budget.deadline)
    audit = _Audit(receipt.nl.data, receipt.capabilities, canonical.budget)
    audit.audit()
    nb, ni, _, _, objective_integer = audit.h[5]
    nonlinear = audit.h[3][1]
    domains = []
    kinds, values = audit.variable_bounds
    for i in range(audit.n):
        canonical.step()
        kind = "continuous"
        if nonlinear - objective_integer <= i < nonlinear or i >= audit.n - ni:
            kind = "integer"
        elif audit.n - nb - ni <= i < audit.n - ni:
            kind = "binary"
        lower, upper = _ordinary_bound(kinds[i], values[i], canonical)
        domains.append((kind, lower, upper))
    objective = _raw_expression(audit.objective_lines, canonical)
    gradient = canonical.affine(terms=((i, canonical.q(v)) for i, v in audit.gradient))
    objective = canonical.add((objective, gradient))
    rows = []
    for i, (kind, values) in enumerate(zip(*audit.row_bounds)):
        canonical.step()
        body = canonical.affine(terms=((j, canonical.q(v)) for j, v in audit.matrix.get(i, ())))
        lower, upper = _ordinary_bound(kind, values, canonical)
        sides = (("==", lower),) if kind == 4 else tuple(
            (sense, bound) for sense, bound in ((">=", lower), ("<=", upper)) if bound is not None)
        for sense, bound in sides:
            canonical.step()
            if len(rows) >= MAX_EXPANDED_ROWS:
                raise Refusal("exact expanded row limit")
            root = canonical.add((body, canonical.affine(-bound)))
            rows.append((sense, root))
    canonical.step()
    return ExactSource(receipt.columns, tuple(domains), audit.objective_sense,
                       tuple(canonical.nodes), objective, tuple(rows))


def read_exact_source(receipt, *, deadline):
    """Revalidate and represent exact raw O+G, affine J rows and domains.

    This does not assert equivalence to any imported input. Fractions represent
    the exact real values of parsed binary64 numbers, not their decimal lexemes.
    """
    try:
        canonical = _Canonical(deadline)
        answer = _exact_source(receipt, canonical)
        revalidate_source(receipt, deadline=deadline)
        canonical.step()
        return answer
    except Refusal:
        raise
    except (AttributeError, TypeError, ValueError, KeyError, IndexError,
            OverflowError, RecursionError) as exc:
        raise Refusal("unsupported exact source representation: " + str(exc)) from exc


def _stored_scalar(value, canonical, *, bound=False):
    if getattr(value, "shape", None) != () or getattr(value, "dtype", None) != "float64":
        raise Refusal("stored scalar binary64 value required for exact equivalence")
    value = float(value)
    if math.isnan(value) or (not bound and not math.isfinite(value)):
        raise Refusal("nonfinite stored scalar in exact equivalence")
    return value if math.isinf(value) else canonical.q(value)


def _imported_source(model, canonical, original_columns, original_to_model):
    # Only this optional comparison imports the caller-selected project runtime.
    canonical.step()
    from discopt.modeling.core import (Model, Objective, Constraint, Variable,
        Constant, BinaryOp, UnaryOp, FunctionCall, SumOverExpression,
        VarType, ObjectiveSense, VALIDATION_GUARD_ATTRS)
    canonical.step()
    if (type(model) is not Model or type(model._objective) is not Objective
            or type(model._variables) is not list or type(model._constraints) is not list
            or not 1 <= len(model._variables) <= MAX_COLUMNS
            or len(model._constraints) > MAX_EXPANDED_ROWS):
        raise Refusal("concrete bounded scalar theorem model required")
    for name in ("_parameters", "_builder_linear_blocks", "_complementarities",
                 "_gdp_factory_disjunctions", "_gdp_factory_disjuncts",
                 "_recentre_inner") + VALIDATION_GUARD_ATTRS:
        if getattr(model, name, None):
            raise Refusal("unrepresented theorem model semantics: " + name)
    if (any(getattr(model, name, None) is not None for name in
            ("_builder", "_builder_linear_objective", "_builder_quadratic_objective"))
            or getattr(model._objective, "_is_placeholder", False)
            or model._num_builder_constraint_rows()):
        raise Refusal("opaque/bulk theorem model semantics")
    if model._objective.sense not in (ObjectiveSense.MINIMIZE, ObjectiveSense.MAXIMIZE):
        raise Refusal("unsupported theorem objective sense")
    count = len(model._variables)
    if count != len(original_columns):
        raise Refusal("original/model ordinal count mismatch")
    selected_positional = original_to_model is None
    if selected_positional:
        positions = tuple(range(count))
    else:
        if type(original_to_model) is not tuple or len(original_to_model) != count:
            raise Refusal("complete original-to-model tuple permutation required")
        positions = original_to_model
    inverse, seen = [None] * count, set()
    for original, position in enumerate(positions):
        canonical.step()
        if type(position) is not int or not 0 <= position < count or position in seen:
            raise Refusal("distinct original-to-model ordinal positions required")
        seen.add(position)
        inverse[position] = original
    columns, domains, variables, identities = [], [], {}, []
    for i, variable in enumerate(model._variables):
        canonical.step()
        if (type(variable) is not Variable or variable.model is not model
                or variable.shape != () or type(variable._index) is not int or variable._index != i
                or type(variable.name) is not str or not variable.name
                or len(variable.name) > MAX_TOKEN_BYTES or id(variable) in variables
                or type(variable.var_type) is not VarType):
            raise Refusal("original ordered scalar theorem variables required")
        lower = _stored_scalar(variable.lb, canonical, bound=True)
        upper = _stored_scalar(variable.ub, canonical, bound=True)
        if lower == math.inf or upper == -math.inf or lower > upper:
            raise Refusal("invalid theorem variable bounds")
        lower = None if lower == -math.inf else lower
        upper = None if upper == math.inf else upper
        columns.append(variable.name)
        domains.append((variable.var_type.value, lower, upper))
        variables[id(variable)] = inverse[i]
        identities.append(id(variable))
    if len(set(columns)) != len(columns):
        raise Refusal("distinct original theorem columns required")
    if selected_positional and tuple(columns) != tuple("x" + str(i) for i in range(count)):
        raise Refusal("selected positional theorem names or an explicit ordinal map required")
    canonical.step(count)
    mapping = OrdinalMapping(id(model), original_columns, positions,
        tuple(columns[j] for j in positions), tuple(identities[j] for j in positions))
    ordered_domains = tuple(domains[j] for j in positions)
    memo, active = {}, set()

    def expression(root):
        stack = [(root, 0, False)]
        while stack:
            node, depth, ready = stack.pop()
            canonical.step()
            if depth > MAX_DEPTH:
                raise Refusal("exact imported expression depth limit")
            identity, kind = id(node), type(node)
            if identity in memo:
                continue
            if not ready and identity in active:
                raise Refusal("cyclic theorem expression")
            if kind is Constant:
                memo[identity] = canonical.affine(_stored_scalar(node.value, canonical))
                continue
            if kind is Variable:
                if identity not in variables:
                    raise Refusal("foreign theorem variable")
                memo[identity] = canonical.affine(terms=((variables[identity], Fraction(1)),))
                continue
            if kind is BinaryOp and node.op in ("+", "-", "*", "/", "**"):
                children, operation = (node.left, node.right), node.op
            elif kind is UnaryOp and node.op in ("neg", "-"):
                children, operation = (node.operand,), "neg"
            elif kind is SumOverExpression:
                children, operation = node.terms, "sum"
            elif kind is FunctionCall and node.func_name in ("log", "exp"):
                children, operation = node.args, node.func_name
                if len(children) != 1:
                    raise Refusal("ordinary unary theorem function required")
            else:
                raise Refusal("unsupported exact theorem expression")
            if type(children) not in (tuple, list) or len(children) > MAX_EQUIVALENCE_NODES:
                raise Refusal("bounded persistent theorem children required")
            if not ready:
                active.add(identity)
                canonical.step(len(children))
                stack.append((node, depth, True))
                stack.extend((child, depth + 1, False) for child in reversed(children))
                continue
            parts = tuple(memo[id(child)] for child in children)
            if operation == "sum":
                answer = canonical.add(parts)
            elif operation == "neg":
                answer = canonical.neg(parts[0])
            elif operation in ("log", "exp"):
                answer = canonical.intern((operation, parts[0]))
            else:
                answer = canonical.binary(operation, *parts)
            memo[identity] = answer
            active.remove(identity)
        return memo[id(root)]

    objective = expression(model._objective.expression)
    rows = []
    for row in model._constraints:
        canonical.step()
        if (type(row) is not Constraint or row.sense not in ("==", "<=", ">=")
                or type(row.rhs) not in (int, float) or row.rhs != 0):
            raise Refusal("explicit zero-RHS theorem constraints required")
        root = expression(row.body)
        if canonical.nodes[root][0] != "affine":
            raise Refusal("only exactly affine theorem rows supported")
        rows.append(canonical.comparison_row(row.sense, root))
    canonical.step()
    sense = "minimize" if model._objective.sense == ObjectiveSense.MINIMIZE else "maximize"
    return (ordered_domains, sense, objective, tuple(rows)), mapping


def verify_imported_model(receipt, model, *, deadline, original_to_model=None):
    """Prove supported raw/imported exact real-model equivalence or refuse.

    Compare the actual theorem input, not its importer metadata or point values.
    Nonlinear identity preserves every partial-domain operand. Recheck before
    publication; this successful call grants no authority over later mutations.
    Native stored-model equivalence remains a separate consumer obligation.
    The default maps selected x0,x1,... positions to original ordinals. An
    explicit tuple permutation supports other names/orders only after complete
    inverse-mapped equivalence replay. Original sidecar labels remain unchanged.
    """
    try:
        canonical = _Canonical(deadline)
        raw = _exact_source(receipt, canonical)
        rows = tuple(canonical.comparison_row(sense, root) for sense, root in raw.rows)
        expected = raw.domains, raw.sense, raw.objective, rows
        prior_mapping = None
        for _ in range(2):
            actual, mapping = _imported_source(model, canonical, raw.columns, original_to_model)
            canonical.step()
            if actual != expected:
                raise Refusal("exact raw/imported model equivalence mismatch")
            if prior_mapping is not None and mapping != prior_mapping:
                raise Refusal("original/model ordinal ownership changed during equivalence check")
            prior_mapping = mapping
            revalidate_source(receipt, deadline=deadline)
        canonical.step()
        return replace(raw, mapping=mapping)
    except Refusal:
        raise
    except (ImportError, AttributeError, TypeError, ValueError, KeyError, IndexError,
            OverflowError, RecursionError) as exc:
        raise Refusal("unsupported exact theorem model: " + str(exc)) from exc
