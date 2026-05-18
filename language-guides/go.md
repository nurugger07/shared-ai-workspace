# Go Language Guide

*Idiomatic Go: simple, explicit, and readable*

---

## 🎯 Core Philosophy

- **Clarity over cleverness**: Go favors straightforward code over elegant abstractions
- **Explicit over implicit**: Make behavior and error paths obvious
- **Small interfaces**: Prefer composing small interfaces over large ones
- **Errors are values**: Handle them explicitly, don't ignore them
- **Standard library first**: Reach for stdlib before adding dependencies

---

## 🔧 Code Style & Conventions

### **Naming**
- Use short, descriptive names — context provides meaning (`u` for user in a user function, `cfg` for config)
- Acronyms are all-caps: `userID`, `httpClient`, `parseURL`
- Unexported names for package-internal use; only export what callers need
- Receiver names should be short and consistent: `func (u *User) Save()` — not `self` or `this`

### **Package Design**
- Package names are lowercase, single words — no underscores or mixed case
- Package name should describe what it provides, not what it contains (`http` not `httputils`)
- Avoid `util`, `common`, `misc` — these are signs of poor factoring
- One concept per package; avoid circular dependencies

### **Functions**
- Functions should do one thing well
- Prefer returning `(value, error)` over panicking
- Keep function signatures small — if you need many parameters, use a struct
- Accept interfaces, return concrete types

```go
// Good: small interface, concrete return
func NewServer(l Listener, h Handler) *Server { ... }

// Good: struct for multiple options
type ServerConfig struct {
    Addr    string
    Timeout time.Duration
}
func NewServer(cfg ServerConfig) *Server { ... }
```

---

## 🛡️ Error Handling

- **Always handle errors** — never assign to `_` unless you've consciously decided to ignore
- Wrap errors with context using `fmt.Errorf("doing X: %w", err)`
- Use `errors.Is` and `errors.As` for error inspection, not string matching
- Define sentinel errors for conditions callers need to check: `var ErrNotFound = errors.New("not found")`
- Reserve `panic` for truly unrecoverable states (programmer errors, not runtime conditions)

```go
// Good: wrap with context
if err := db.QueryRow(q).Scan(&id); err != nil {
    return fmt.Errorf("fetching user %s: %w", userID, err)
}

// Good: sentinel error
if errors.Is(err, ErrNotFound) {
    return nil, ErrNotFound
}
```

---

## 🏗️ Interfaces & Types

- **Define interfaces where they're used**, not where types are defined
- Keep interfaces small — one or two methods is ideal
- Use `struct` embedding for composition, not inheritance
- Use type aliases sparingly; prefer named types for domain clarity

```go
// Good: small interface defined at point of use
type UserStore interface {
    FindByID(ctx context.Context, id string) (*User, error)
}

// Good: named type for domain clarity
type UserID string
type Email string
```

---

## 🔄 Concurrency

- **Don't communicate by sharing memory; share memory by communicating** (channels)
- Always document goroutine ownership and lifetime
- Use `context.Context` for cancellation and deadline propagation — pass it as the first argument
- Prefer `sync.WaitGroup` or `errgroup` over raw goroutine counts
- Use `sync.Mutex` for simple shared state; channels for coordination

```go
// Good: context as first param
func FetchUser(ctx context.Context, id string) (*User, error) { ... }

// Good: errgroup for concurrent work with error collection
g, ctx := errgroup.WithContext(ctx)
g.Go(func() error { return fetchA(ctx) })
g.Go(func() error { return fetchB(ctx) })
if err := g.Wait(); err != nil { ... }
```

---

## 🧪 Testing

- Test behavior, not implementation — test through the public API
- Use table-driven tests for multiple input/output scenarios
- Use `t.Helper()` in test helpers to get accurate line numbers on failures
- Prefer `testify/assert` only when it meaningfully reduces noise; stdlib `testing` is often enough
- Test file names: `foo_test.go` in the same package for white-box, `foo_test` package for black-box

```go
// Good: table-driven test
func TestParseEmail(t *testing.T) {
    tests := []struct {
        name    string
        input   string
        want    string
        wantErr bool
    }{
        {"valid", "user@example.com", "user@example.com", false},
        {"empty", "", "", true},
        {"no domain", "user@", "", true},
    }
    for _, tt := range tests {
        t.Run(tt.name, func(t *testing.T) {
            got, err := ParseEmail(tt.input)
            if (err != nil) != tt.wantErr {
                t.Fatalf("ParseEmail(%q) error = %v, wantErr %v", tt.input, err, tt.wantErr)
            }
            if got != tt.want {
                t.Errorf("got %q, want %q", got, tt.want)
            }
        })
    }
}
```

---

## 🔒 Security Patterns

- **Never interpolate user input into SQL** — use parameterized queries
- Validate and sanitize all external inputs at the boundary
- Use `crypto/rand` for secure random values, never `math/rand`
- Store secrets in environment variables or a secrets manager, never in source
- Set timeouts on all HTTP clients and servers — no unbounded operations

```go
// Good: parameterized query
row := db.QueryRowContext(ctx, "SELECT id FROM users WHERE email = $1", email)

// Good: secure random token
b := make([]byte, 32)
if _, err := rand.Read(b); err != nil { ... }
token := base64.URLEncoding.EncodeToString(b)
```

---

## 🚀 Pre-Commit Checks

- `go fmt ./...` — format all code
- `go vet ./...` — catch common mistakes
- `staticcheck ./...` — extended static analysis
- `go test ./...` — all tests pass
- `go mod tidy` — dependencies are clean

---

## 🚫 Anti-Patterns to Avoid

- **Naked returns** in long functions — they obscure what's being returned
- **`interface{}`/`any` everywhere** — use generics or concrete types
- **Global state** — makes testing and concurrency hard
- **Goroutine leaks** — always ensure goroutines can exit
- **Ignoring context cancellation** — check `ctx.Err()` in long loops
- **Over-engineering with channels** — a mutex is often simpler and clearer

---

*Follow the [Effective Go](https://go.dev/doc/effective_go) and [Go Code Review Comments](https://github.com/golang/go/wiki/CodeReviewComments) guides for deeper reference.*
