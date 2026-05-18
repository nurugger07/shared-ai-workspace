# Pre-Commit Checklist

Use this checklist before committing code to ensure quality and consistency.

## 🎯 Code Quality Standards

- [ ] **Single responsibility**: Each module has a clear, focused purpose
- [ ] **Clear naming**: Functions and variables are descriptively named
- [ ] **Minimal dependencies**: No unnecessary complexity or dependencies
- [ ] **Clarity before cleverness**: Code is readable and straightforward
- [ ] **Explicit over implicit**: Clear error handling and state management

## 🧪 Testing Requirements

- [ ] **Test Coverage**: All new code has comprehensive tests
- [ ] **Unit Tests**: Individual components are thoroughly tested
- [ ] **Integration Tests**: Full functionality is tested end-to-end
- [ ] **Edge Case Coverage**: Error conditions and boundaries tested
- [ ] **No Regressions**: All existing tests still pass
- [ ] **Behavioral focus**: Tests verify behavior, not implementation details

## 🛡️ Production Safety

- [ ] **Backward Compatible**: Changes maintain existing API compatibility
- [ ] **Graceful Degradation**: Proper error handling with backoff and retry
- [ ] **Configuration Driven**: All behavior configurable via environment variables
- [ ] **Rollback Safe**: Changes can be easily reverted if needed
- [ ] **Error Handling**: Comprehensive logging with structured context

## 🔧 Language-Specific Standards

Review the relevant language guide and apply its standards before committing:
- **Elixir**: `language-guides/elixir.md`
- **Go**: `language-guides/go.md`
- **JavaScript**: `language-guides/javascript.md`
- **TypeScript**: `language-guides/typescript.md`

## 📝 Documentation & Communication

- [ ] **Code Comments**: Explain *why*, not *what* - focus on business logic and decisions
- [ ] **Docs updated**: Relevant documentation reflects the changes
- [ ] **Configuration**: All new options documented with sensible defaults
- [ ] **Commit Message**: Clear, descriptive commit message following project conventions

## 🚀 Final Checks

- [ ] **Linter**: Code passes all linter checks
- [ ] **Formatter**: Code is properly formatted
- [ ] **Type checks**: No type warnings or errors
- [ ] **Tests**: All tests pass
- [ ] **Dependencies**: No unused dependencies introduced

---

*This checklist ensures code quality, maintainability, and production readiness. Check off each item before committing.*
