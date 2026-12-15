# Atlas DSA Tutor frontend

The React/Vite frontend fetches its problem bank from `GET /problems`. No problem data is hardcoded in the application. Until that endpoint is available, the problem browser shows the request error and offers a retry; the concept and difficulty selectors remain available.

## Run locally

From this directory:

```powershell
npm install
npm run dev
```

Set `VITE_API_URL` in `.env` to the backend base URL (for example, the teammate-provided ngrok URL). If it is unset, the existing `/api` base URL and Vite development proxy are used. Do not add endpoint URLs to individual components.

## Required backend problem API contract

Implement `GET /problems` and return a JSON object with a `problems` array:

```json
{
  "problems": [
    {
      "id": 1,
      "slug": "valid-parentheses",
      "title": "Valid Parentheses",
      "category": "Stacks",
      "concept": "Stacks",
      "difficulty": "Easy",
      "description": "Complete problem statement.",
      "input_format": "Optional input format.",
      "output_format": "Optional output format.",
      "constraints": ["Optional constraint."],
      "examples": [
        {
          "input": "s = \"()\"",
          "output": "True",
          "explanation": "Optional explanation."
        }
      ],
      "hints": ["Optional hint."],
      "starter_code": "def is_valid(s: str) -> bool:\\n    pass\\n"
    }
  ]
}
```

Contract details:

- Return exactly 40 unique problems: 15 Easy, 15 Medium, and 10 Hard.
- Every concept must have at least one problem at each difficulty.
- `concept` must be one of: `Arrays`, `Strings`, `Linked Lists`, `Stacks`, `Queues`, `Searching and Sorting`, `Trees`, `Recursion and Backtracking`, `Hashing`, or `Dynamic Programming`.
- `category` contains the same value as `concept` for clients that use the category field name.
- `difficulty` must be exactly `Easy`, `Medium`, or `Hard`.
- `id` is a unique number or string. `slug` is a unique, non-empty string and is the identifier sent to `POST /submit` as `problem_id`.
- The existing Stack problems must retain their identifiers: `1` / `valid-parentheses`, `2` / `min-stack`, `3` / `daily-temperatures`, and `4` / `evaluate-rpn`.
- `title`, `description`, and `starter_code` are required strings. Format fields and constraints, examples, and hints are optional. `constraints` and `hints` may be a string or an array of strings. Example `input` and `output` are required strings; `explanation` is optional.

The frontend validates the response shape and duplicate slugs, filters problems by exact concept/difficulty matches, and displays an empty state for an empty result. It does not supply or substitute a mock problem bank.

## Existing API requests

The existing Axios client and API base URL are shared by all requests:

- `POST /submit`: unchanged payload, including `user_id`, selected problem `slug` as `problem_id`, and editor `code`.
- `POST /chat`: unchanged `messages` payload.
- `GET /attempts/{user_id}/{misconception_id}`: unchanged attempts integration.

The app's existing code editor, test results, AI evaluation, tutor, agent terminal, and learning panels remain in place. Backend integration for `GET /problems` is pending and must be tested against the actual backend/ngrok service.
