# JavaScript Language Guide

*The Good Parts style - focused on clarity, composition, and avoiding common pitfalls*

---

## 🎯 Core Philosophy

### **JavaScript: The Good Parts Approach**
- Prefer **functions over classes** unless classes provide clarity
- Favor **composition** and **pure functions**
- Keep scope tight: declare variables as late as possible
- Minimize use of global state or side effects

### **Avoid JavaScript Pitfalls**
- Avoid implicit coercion, use `===` and `!==`
- Avoid `with`, `eval`, `this`-binding confusion, and the `arguments` object
- Use `const` and `let`; avoid `var`
- Avoid unnecessary abstraction or class usage when closures or plain objects suffice

---

## 🔧 Code Organization

### **Variable Declarations**
```javascript
// Good: const and let, clear intent
const userConfig = { theme: 'dark' };
let currentStep = 1;

// Bad: var, unclear scope
var data = getData();
```

### **Function Style**
```javascript
// Good: Pure functions, clear purpose
const calculateTotal = (items) => 
  items.reduce((sum, item) => sum + item.price, 0);

// Good: Closures for encapsulation
const createCounter = () => {
  let count = 0;
  return () => ++count;
};

// Avoid: Complex class hierarchies when simple functions work
```

### **Object Composition**
```javascript
// Good: Composition over inheritance
const withLogging = (obj) => ({
  ...obj,
  log: (message) => console.log(`${obj.name}: ${message}`)
});

// Good: Factory functions
const createUser = (name, email) => ({
  name,
  email,
  isActive: true,
  activate: () => ({ ...user, isActive: true })
});
```

---

## 🛡️ Error Handling

### **Explicit Error Handling**
```javascript
// Good: Explicit error handling
const parseUserData = (data) => {
  try {
    return { success: true, user: JSON.parse(data) };
  } catch (error) {
    return { success: false, error: error.message };
  }
};

// Good: Fail fast with meaningful messages
const validateEmail = (email) => {
  if (!email) throw new Error('Email is required');
  if (!email.includes('@')) throw new Error('Invalid email format');
  return email.toLowerCase();
};
```

---

## 🎯 Modern JavaScript Patterns

### **Array and Object Operations**
```javascript
// Good: Functional array methods
const activeUsers = users
  .filter(user => user.isActive)
  .map(user => ({ ...user, lastSeen: new Date() }));

// Good: Destructuring with defaults
const { theme = 'light', fontSize = 14 } = userPreferences;

// Good: Spread for immutable updates
const updatedUser = { ...user, lastLogin: Date.now() };
```

### **Async/Await Patterns**
```javascript
// Good: Clear async patterns
const fetchUserData = async (userId) => {
  try {
    const response = await api.get(`/users/${userId}`);
    return response.data;
  } catch (error) {
    console.error(`Failed to fetch user ${userId}:`, error);
    throw new Error('User data unavailable');
  }
};
```

---

## 📋 Code Quality Standards

### **Naming Conventions**
- **Functions**: Use verbs (`getUserById`, `calculateTotal`, `validateInput`)
- **Variables**: Use nouns (`userList`, `totalAmount`, `isValid`)
- **Constants**: Use UPPER_SNAKE_CASE (`MAX_RETRY_COUNT`, `API_BASE_URL`)

### **Function Guidelines**
- **Single responsibility**: Each function does one thing well
- **Pure functions preferred**: Predictable inputs → predictable outputs
- **Side effects explicit**: Make side effects obvious and contained
- **Small and focused**: Aim for functions that fit on screen

### **Comments and Documentation**
```javascript
// Good: Explain why, not what
// Retry failed requests to handle temporary network issues
const retryRequest = async (request, maxRetries = 3) => {
  // Implementation...
};

// Good: Document complex business logic
/**
 * Calculates shipping cost based on weight, distance, and service level.
 * Uses zone-based pricing with weight tiers for optimization.
 */
const calculateShipping = (weight, distance, serviceLevel) => {
  // Implementation...
};
```

---

## 🚫 Anti-Patterns to Avoid

### **Common Pitfalls**
```javascript
// Bad: Implicit coercion
if (user.id == "123") { /* ... */ }

// Good: Explicit comparison
if (user.id === "123") { /* ... */ }

// Bad: Complex this binding
function UserManager() {
  this.users = [];
  this.addUser = function(user) {
    this.users.push(user);
  };
}

// Good: Simple object or closure
const createUserManager = () => {
  const users = [];
  return {
    addUser: (user) => users.push(user),
    getUsers: () => [...users]
  };
};
```

---

*This guide emphasizes clarity, predictability, and leveraging JavaScript's functional capabilities while avoiding its problematic features.*