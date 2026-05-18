# Pull Request Requirements

*Standards for all pull requests before merge*

---

## 📋 Code Quality Standards

1. **Test Coverage**: New code must have minimum 80% test coverage
2. **No Regressions**: All existing functionality must continue to work
3. **Production Safety**: Code must be safe to merge without breaking production

---

## 🧪 Testing Requirements

- **Unit Tests**: All new functions and classes must have unit tests
- **Integration Tests**: New features must have integration test coverage
- **Regression Tests**: Existing test suite must continue to pass
- **Edge Case Coverage**: Test error conditions and boundary cases

---

## 🛡️ Production Safety Checklist

- **Backward Compatible**: Changes don't break existing API contracts
- **Graceful Degradation**: New features fail safely if disabled
- **Configuration Driven**: New behavior should be configurable when possible
- **Rollback Safe**: Changes can be easily reverted if issues arise

---

## 👥 Code Review Process

- **Security Review**: Required for authentication/authorization changes
- **Performance Review**: Required for changes affecting request paths
- **Documentation**: Update relevant docs and code comments
- **Testing Evidence**: Include test results and coverage reports

---

## 📝 PR Description Template

```markdown
## Summary
[Brief description of changes and why they're needed]

## Work Item
References: Work Item X.Y

## Changes Made
- [Specific change 1 with impact]
- [Specific change 2 with impact]
- [Configuration/environment changes]

## Testing
- Coverage: X% (include report link)
- Tests added: [list key test scenarios]
- Manual testing: [what was verified manually]

## Deployment Notes
- [ ] Configuration changes needed: [list any new env vars]
- [ ] Migration steps: [if database/data changes needed]
- [ ] Rollback procedure: [how to revert if issues]
- [ ] Feature flags: [if applicable]

## Review Focus
- [ ] Security implications (if auth/data handling changes)
- [ ] Performance impact (if request path changes)
- [ ] Breaking changes (API/config compatibility)
```

---

## 🎯 Review Focus Areas

### For Security Changes
- Authentication/authorization logic
- Data handling and validation
- Access control modifications
- Credential management

### For Performance Changes
- Request path modifications
- Database query impact
- Resource utilization
- Caching strategies

### For API Changes
- Backward compatibility
- Contract modifications
- Version management
- Client impact assessment

---

*These requirements ensure all changes meet production standards before merge.* 