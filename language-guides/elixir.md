# Elixir Language Guide

*Idiomatic Elixir: pattern matching, small focused modules, and explicit pipelines*

---

## 🎯 Core Philosophy

- **Single responsibility**: One concept per module, one module per file
- **Pattern matching over conditionals**: Prefer multiple function clauses over case/cond
- **Pipelines for transformation**: Use `|>` for data transformation chains
- **Explicit over implicit**: Make state, errors, and side effects obvious
- **Document the public surface**: `@doc` on public functions, `@moduledoc false` on internals

---

## 🏗️ Module Structure

### **Public API with defdelegate**
Expose a clean top-level API that delegates to focused submodules:

```elixir
defmodule Inflex do
  @external_resource "README.md"
  @moduledoc "README.md"
             |> File.read!()
             |> String.split("<!-- MDOC !-->")
             |> Enum.fetch!(1)

  defdelegate camelize(word), to: Inflex.Camelize
  defdelegate camelize(word, option), to: Inflex.Camelize
  defdelegate singularize(word), to: Inflex.Pluralize
  defdelegate pluralize(word), to: Inflex.Pluralize
end
```

### **Internal Modules**
- Use `@moduledoc false` on internal modules — only document the public surface
- Define module-level constants as module attributes

```elixir
defmodule Inflex.Pluralize do
  @moduledoc false

  @uncountable ["aircraft", "deer", "fish", "sheep", ...]

  @singular [
    {~r/(child)ren/i, "\\1"},
    {~r/s$/i, ""}
  ]
end
```

---

## 🔧 Functions & Patterns

### **Multiple Function Clauses over case/cond**
```elixir
# Good: pattern matching in function heads
def singularize(word) when is_atom(word) do
  find_match(@singular, to_string(word))
end
def singularize(word), do: find_match(@singular, word)

# Good: guard clauses for validation
def days_ago(days, date) when days >= 0 do
  calculate_date_for_days(date, -days)
end
def days_ago(days, _) when days < 0 do
  raise ArgumentError, message: "Number of days must be zero or greater"
end
```

### **Pipeline Style**
```elixir
def parse(lines) do
  lines
  |> parse_lines()
  |> validations()
  |> build_tree()
end

defp covert_date_to_days(date) do
  date
  |> validate()
  |> days_for_date()
end
```

### **Short, Named Private Helpers**
Break complex logic into small, descriptively named private functions:

```elixir
defp find_match(set, word) do
  cond do
    uncountable?(word) -> word
    @default -> replace_match(set, word)
  end
end

defp replace_match(set, word) do
  find_in_set(set, word) |> replace(word)
end

defp find_in_set(set, word) do
  Enum.find(set, fn {reg, _} -> Regex.match?(reg, word) end)
end
```

### **Default Arguments**
Use naturally for optional parameters:

```elixir
def today, do: :erlang.date
def yesterday(date \\ today()), do: calculate_date_for_days(date, -1)
def days_ago(days, date \\ today())
```

---

## 📝 Documentation

- `@doc` on all public functions with `## Examples` and iex doctests
- Pull README into `@moduledoc` via `@external_resource` for library modules
- Minimal inline comments — code should speak for itself

```elixir
@doc """
Singularize a word.

## Examples

    iex> Inflex.singularize("dogs")
    "dog"

    iex> Inflex.singularize("people")
    "person"

"""
defdelegate singularize(word), to: Inflex.Pluralize
```

---

## 🛡️ Error Handling

- Custom exceptions for invalid states, raised via a helper
- `{:ok, value}` / `{:error, reason}` tuples for recoverable errors
- `ArgumentError` for programmer errors (bad inputs)

```elixir
# Custom exception helper
defp raise_error(error, line, data \\ nil) do
  raise(CalliopeException, error: error, line: line, data: data)
end

# Tuple-based recoverable errors
def validate_attributes(attributes) do
  if Regex.match?(~r/#{@validate}/, attributes) || attributes == "" do
    {:ok, attributes}
  else
    {:error, attributes}
  end
end

# ArgumentError for bad programmer input
def days_ago(_, _) do
  raise ArgumentError, message: "Number of days must be zero or greater"
end
```

---

## 🔄 OTP & GenServer

- Public API functions clearly separated from callbacks at the top of the module
- `alias` at the top to keep module references short
- State machines modeled with maps, pattern matched in function heads
- `handle_continue` for post-init setup work

```elixir
defmodule TrafficController.LightController do
  use GenServer
  require Logger

  alias TrafficController.ShortTimer
  alias TrafficController.LongTimer

  @states %{
    S0: %{farm: :red, highway: :green},
    S1: %{farm: :red, highway: :yellow},
    S2: %{farm: :green, highway: :red},
    S3: %{farm: :yellow, highway: :red}
  }

  # Public API
  def start_link(_), do: GenServer.start_link(__MODULE__, @states[:S0], name: __MODULE__)
  def vehicle_detected, do: GenServer.call(__MODULE__, :vehicle_detected)
  def can_go?, do: GenServer.call(__MODULE__, :can_go?)

  # Callbacks
  def init(state), do: {:ok, state, {:continue, :reset}}

  def handle_continue(:reset, state) do
    LongTimer.start_timer()
    {:noreply, state}
  end

  def handle_call(:can_go?, _from, %{farm: :green} = state), do: {:reply, true, state}
  def handle_call(:can_go?, _from, state), do: {:reply, false, state}
end
```

---

## 🧪 Testing

- `test :atom_name` style for test names
- `import Module` at top for clean call syntax (no module prefix needed)
- Exhaustive case coverage — enumerate edge cases thoroughly
- No mocking — test real behavior through the public API

```elixir
defmodule InflexTest do
  use ExUnit.Case

  import Inflex

  test :singularize do
    assert "user"     == singularize("users")
    assert "sheep"    == singularize("sheep")
    assert "child"    == singularize("children")
    assert "database" == singularize("databases")
    assert "Person"   == singularize("People")
    assert "bus"      == singularize(:buses)
  end

  test :pluralize do
    assert "users"    == pluralize("user")
    assert "sheep"    == pluralize("sheep")
    assert "children" == pluralize("child")
    assert "buses"    == pluralize(:bus)
  end
end
```

---

## 🔒 Security Patterns

- **Always verify ownership** before allowing updates/deletes
- Use `Repo.get_by(Schema, id: id, user_id: user_id)` for ownership verification
- Fail fast with `:unauthorized` for access violations
- Validate inputs explicitly at boundaries

---

## ⚙️ Configuration

- `Application.compile_env/3` for compile-time configuration
- `Application.get_env/3` for runtime configuration
- Document all configuration options with examples

---

## 🚫 Anti-Patterns to Avoid

- **Large multi-step functions** — break into small composable helpers
- **Unnecessary `cond` or `case`** when pattern matching in function heads works
- **Generic maps for domain objects** — use structs when returning domain data
- **Macros without clear need** — introduce metaprogramming only when it truly pays off
- **Silent error swallowing** — always handle or propagate errors explicitly
