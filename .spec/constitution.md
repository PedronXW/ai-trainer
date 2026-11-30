# Project Constitution

Non-negotiable project rules. Each rule carries an executable check
(`- scan: <command>`) that `specs constitution scan` runs against the repository.
The command MUST have empty output when the rule is respected — any output is a
violation, traced to file and line. **Without proof, the rule does not close a feature.**

> Scans use `grep -r n` (zero dependencies). If a scan command does not exist in
> the environment, `specs constitution` answers **NOT-VERIFIED (exit 1)** — never
> a false "respected".

---

## C-PRIV-001 — A student's grade is never exposed to another student

`scan: grep -rniE --include='*.py' --include='*.ts' --include='*.tsx' --include='*.js' --include='*.jsx' --include='*.rs' --include='*.go' --include='*.java' --exclude-dir=.git --exclude-dir=.spec --exclude-dir=node_modules 'nota[[:space:]]+(do|de|por|para)[[:space:]]+aluno|grade[[:space:]]+(by|of|for)[[:space:]]+student' src/ app/ lib/ 2>/dev/null`

Results indicate code exposing one student's grade — possibly to another student.

## C-PRIV-002 — A student's personal data never goes into a log

`scan: grep -rniE --include='*.py' --include='*.ts' --include='*.tsx' --include='*.js' --include='*.jsx' --include='*.rs' --include='*.go' --include='*.java' --exclude-dir=.git --exclude-dir=.spec --exclude-dir=node_modules --exclude='*.test.js' --exclude='*.test.ts' --exclude='*.test.tsx' --exclude='*.test.jsx' --exclude='*.spec.js' --exclude='*.spec.ts' --exclude='*_test.py' --exclude='test_*.py' --exclude='*_test.go' 'logger\.(info|debug|warn|error)|console\.log|print\(' src/ app/ lib/ 2>/dev/null | grep -iE 'cpf|cnpj|email|telefone|documento|matricula|nascimento|rgm|password|senha|document|enrollment|birth|phone'`

Points to a log that may contain personal data (cpf, email, ...). Personal data
must never enter a log.

## C-PRIV-003 — Student list is not leaked through a public endpoint

`scan: grep -rniE --include='*.py' --include='*.ts' --include='*.tsx' --include='*.js' --include='*.jsx' --exclude-dir=.git --exclude-dir=.spec --exclude-dir=node_modules 'alunos|listStudents|students' src/ app/ 2>/dev/null | grep -viE 'test|mock|fake|private|auth|admin|role'`

Flags a route/controller that may list students without authorization.

## C-PRIV-004 — Password/token never in plain text

`scan: grep -rniE --include='*.py' --include='*.ts' --include='*.tsx' --include='*.js' --include='*.jsx' --include='*.rs' --include='*.go' --include='*.java' --exclude-dir=.git --exclude-dir=.spec --exclude-dir=node_modules --exclude-dir=.venv --exclude-dir=test --exclude-dir=tests '"(senha|password|token|api[_k]?ey|secret)[[:space:]]*[:=][[:space:]]*[^[:space:]]{6,}"' . 2>/dev/null`

Credential leak in plain text in the code. Credentials come from secrets/environment.

## C-DATA-001 — Personal data is removed when an account is deleted

`scan: grep -rniE --include='*.py' --include='*.ts' --include='*.tsx' --include='*.js' --include='*.jsx' --include='*.sql' --exclude-dir=.git --exclude-dir=.spec --exclude-dir=node_modules '(delete|destroy|remove)[[:space:]]+(user|account|aluno|graduation)' src/ app/ 2>/dev/null | grep -viE 'phone|email|tombstone|soft|logical|hard'`

Account (account/student) removal cannot preserve personal data without anonymization.

## C-AUDIT-001 — Unauthorized access is blocked on personal-data endpoints

`scan: grep -rniE --include='*.py' --include='*.ts' --include='*.tsx' --include='*.js' --include='*.jsx' --exclude-dir=.git --exclude-dir=.spec --exclude-dir=node_modules 'app\.(get|post|put|delete)|@(Get|Post|Put|Delete)|@app\.route|@router\.(get|post)|router\.(get|post|put|delete)|def (get|post|put|delete)' src/ app/ 2>/dev/null | grep -iE 'aluno|cpf|matricula|nota|student|grade' | grep -viE '(auth|jwt|token|role|permission|session|middleware|guard|require)'`

Endpoint that handles personal data with no nearby evidence of access control.

## C-OPS-001 — No secret/private imports

`scan: grep -rniE --include='*.py' --include='*.ts' --include='*.tsx' --include='*.js' --include='*.jsx' --include='*.rs' --include='*.go' --exclude-dir=.git --exclude-dir=.spec --exclude-dir=node_modules '((from|import|require)[[:space:]]+)(["'"'"'])[^"'"'"']*(/private/|/secret/|/internal/)('"'"'|")' src/ 2>/dev/null`

Do not cross module boundaries via internal/secret paths.

---

## How to edit this constitution

- Never **delete** a rule without replacing it with another — a constitution is to
  be hardened, not softened.
- When adding a rule, also add its executable `scan:` (a rule without proof is
  only opinion).
- `specs constitution` runs all scans; the agent reports the exit code
  (0 = respected; 1 = violation; 1 = NOT-VERIFIED if a scan command is missing).
  A feature does not close with a violated or unverified constitution.