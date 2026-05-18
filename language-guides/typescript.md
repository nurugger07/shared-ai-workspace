# TypeScript Language Guide

*Strong typing for better collaboration and fewer runtime surprises*

---

## 🎯 Core Philosophy

### **TypeScript Principles**
- Prefer **explicit types** over inference when it aids understanding
- Use **readonly** where applicable for immutability
- Structure types with **interfaces or type aliases** for clarity
- Narrow types before use, especially for external data
- Avoid complex type-level programming unless necessary for safety

### **Type Safety Goals**
- **Catch errors at compile time**, not runtime
- **Make invalid states unrepresentable** through good type design
- **Enable confident refactoring** through strong type contracts
- **Improve developer experience** with better IDE support

---

## 🔧 Type Definitions

### **Explicit Type Annotations**
```typescript
// Good: Clear function signatures
const calculateDiscount = (
  price: number, 
  discountPercent: number
): number => {
  return price * (1 - discountPercent / 100);
};

// Good: Object type definitions
interface UserPreferences {
  readonly theme: 'light' | 'dark';
  readonly fontSize: number;
  readonly notifications: boolean;
}

// Good: Array and return types
const getActiveUsers = (users: User[]): User[] => {
  return users.filter(user => user.isActive);
};
```

### **Union Types and Narrowing**
```typescript
// Good: Union types for explicit states
type LoadingState = 
  | { status: 'idle' }
  | { status: 'loading' }
  | { status: 'success'; data: User[] }
  | { status: 'error'; error: string };

// Good: Type narrowing
const handleUserData = (state: LoadingState) => {
  switch (state.status) {
    case 'idle':
      return 'Ready to load';
    case 'loading':
      return 'Loading...';
    case 'success':
      return `Loaded ${state.data.length} users`;
    case 'error':
      return `Error: ${state.error}`;
  }
};
```

---

## 🏗️ Interface Design

### **Interfaces vs Types**
```typescript
// Good: Interfaces for object shapes that might extend
interface ApiResponse<T> {
  readonly data: T;
  readonly status: number;
  readonly message?: string;
}

// Good: Type aliases for unions and computed types
type UserRole = 'admin' | 'user' | 'guest';
type UserWithRole = User & { role: UserRole };

// Good: Generic constraints
interface Repository<T extends { id: string }> {
  findById(id: string): Promise<T | null>;
  save(entity: T): Promise<T>;
}
```

### **Readonly and Immutability**
```typescript
// Good: Readonly for immutable data
interface Config {
  readonly apiUrl: string;
  readonly timeout: number;
  readonly features: readonly string[];
}

// Good: Readonly arrays
const validateFeatures = (features: readonly string[]): boolean => {
  // features cannot be mutated here
  return features.every(feature => feature.length > 0);
};
```

---

## 🛡️ Type Safety Patterns

### **Type Guards**
```typescript
// Good: Custom type guards
const isUser = (value: unknown): value is User => {
  return typeof value === 'object' && 
         value !== null && 
         'id' in value && 
         'email' in value;
};

// Good: Using type guards
const processUserData = (data: unknown) => {
  if (isUser(data)) {
    // data is now typed as User
    console.log(data.email);
  }
};
```

### **Avoiding `any`**
```typescript
// Bad: any defeats the purpose
const processData = (data: any) => {
  return data.whatever.something;
};

// Good: unknown with narrowing
const processData = (data: unknown) => {
  if (typeof data === 'object' && data !== null && 'value' in data) {
    return data.value;
  }
  throw new Error('Invalid data format');
};

// Good: Generic constraints
const processApiResponse = <T>(response: ApiResponse<T>): T => {
  if (response.status !== 200) {
    throw new Error(response.message || 'Request failed');
  }
  return response.data;
};
```

---

## 🎯 Advanced Patterns

### **Utility Types**
```typescript
// Good: Built-in utility types
interface User {
  id: string;
  name: string;
  email: string;
  isActive: boolean;
}

// Create types for specific use cases
type CreateUserRequest = Omit<User, 'id'>;
type UserSummary = Pick<User, 'id' | 'name'>;
type UserUpdate = Partial<Pick<User, 'name' | 'email'>>;
```

### **Discriminated Unions**
```typescript
// Good: Discriminated unions for state management
type RequestState<T> = 
  | { type: 'idle' }
  | { type: 'loading' }
  | { type: 'success'; data: T }
  | { type: 'error'; error: string };

const renderUserList = (state: RequestState<User[]>) => {
  // TypeScript knows which properties are available
  switch (state.type) {
    case 'loading':
      return 'Loading...';
    case 'success':
      return `Found ${state.data.length} users`;
    case 'error':
      return `Error: ${state.error}`;
    default:
      return 'Ready to load';
  }
};
```

---

## 📋 Configuration and Setup

### **Strict TypeScript Config**
```json
{
  "compilerOptions": {
    "strict": true,
    "noImplicitAny": true,
    "noImplicitReturns": true,
    "noImplicitThis": true,
    "noUnusedLocals": true,
    "noUnusedParameters": true,
    "exactOptionalPropertyTypes": true
  }
}
```

### **Type Organization**
```typescript
// Good: Centralized type definitions
// types/api.ts
export interface ApiResponse<T> {
  data: T;
  status: number;
  message?: string;
}

// types/user.ts
export interface User {
  id: string;
  name: string;
  email: string;
}

// Good: Re-exports for clean imports
// types/index.ts
export type { ApiResponse } from './api';
export type { User } from './user';
```

---

## 🚫 Anti-Patterns to Avoid

### **Type System Abuse**
```typescript
// Bad: Overly complex type gymnastics
type DeepReadonly<T> = {
  readonly [P in keyof T]: T[P] extends object ? DeepReadonly<T[P]> : T[P];
};

// Bad: any escape hatches
const data = response as any;

// Bad: Ignoring type errors
// @ts-ignore
const result = data.something.undefined;

// Good: Simple, clear types
interface ReadonlyUser {
  readonly id: string;
  readonly name: string;
  readonly preferences: readonly string[];
}
```

---

## 🎯 Migration Strategy

### **Gradual Adoption**
- Start with **explicit function parameters and return types**
- Add **interface definitions for data structures**
- Enable **strict mode incrementally**
- Use **type assertions sparingly** and with good reason

### **Team Guidelines**
- **Review type definitions** as carefully as implementation code
- **Prefer type safety over convenience** when in doubt
- **Document complex type decisions** with comments
- **Share common patterns** through team conventions

---

*This guide emphasizes practical TypeScript usage that improves code quality and developer experience without getting lost in type-level complexity.*