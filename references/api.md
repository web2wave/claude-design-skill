# Web2Wave Quiz API Reference

## Authentication

| Property | Value |
|----------|-------|
| **Header Name** | `api_key` |
| **Type** | String |
| **How to get** | Project Settings → API Keys. |

## Base URL

```
https://api.web2wave.com/api
```

---

## Endpoints

### POST /quizzes — Create a Quiz

Create a new quiz.

**Request Body:**
```json
{
  "paywall_id": 123,
  "name": "My Quiz",
  "slug": "my-quiz",
  "theme": "default",
  "language": "en",
  "country": "US",
  "tags": ["tag1"],
  "custom_head_html": "<meta ...>",
  "custom_css": "body { color: black; }",
  "custom_js": { "on_before_submit": "console.log('submit');" },
  "analytics": {
    "meta_pixel_id": "123456",
    "facebook_access_token": "...",
    "tiktok_pixel_id": "...",
    "tiktok_access_token": "..."
  },
  "css_variables": { "--primary-color": "#fff" },
  "no_cookie": false,
  "screens": "{...JSON string...}"
}
```

**Response (201):**
```json
{ "success": 1, "quiz": { "id": 131, "project_id": 78, "slug": "my-quiz", ... } }
```

**curl:**
```bash
curl -X POST https://api.web2wave.com/api/quizzes \
  -H "api_key: $W2W_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"paywall_id":123,"name":"My Quiz","slug":"my-quiz"}'
```

---

### GET /quizzes — List Quizzes

Query: `?with_deleted=false` (optional)

```bash
curl -H "api_key: $W2W_API_KEY" "https://api.web2wave.com/api/quizzes"
```

Response:
```json
{ "success": 1, "quizzes": [ { "id": 131, "name": "My Quiz", "slug": "my-quiz" } ] }
```

---

### GET /quizzes/{quizId} — Get Quiz

```bash
curl -H "api_key: $W2W_API_KEY" "https://api.web2wave.com/api/quizzes/131"
```

Response includes full quiz object with embedded screens.

---

### PUT /quizzes/screens — Upsert Screens

**This is the main endpoint for the skill — it pushes the generated screens array into an existing quiz.**

**Request Body:**
```json
{
  "quiz_id": 131,
  "screens": "[{\"id\":\"welcome\",\"content\":[...]}]"
}
```

Note: `screens` is a **JSON-encoded string**, not an object.

**Response (200):** `{ "success": 1 }`

**curl:**
```bash
curl -X PUT https://api.web2wave.com/api/quizzes/screens \
  -H "api_key: $W2W_API_KEY" \
  -H "Content-Type: application/json" \
  -d "$(jq -n --arg s "$(cat screens.json)" '{quiz_id: 131, screens: $s}')"
```

---

### POST /quizzes/versions — Publish Version

After updating screens, call this to cut a new version (so it goes live).

```bash
curl -X POST https://api.web2wave.com/api/quizzes/versions \
  -H "api_key: $W2W_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"quiz_id": 131}'
```

Response: `{ "success": 1, "version": 2 }`

---

### GET /quizzes/versions — List Versions

Query: `?quiz_id=131` (required)

Response includes `{ version, date, first_event_date, last_event_date, count_users }` per entry — useful for A/B comparison.

---

### PUT /quizzes/custom-css — Custom CSS

Form-encoded body: `quiz_id`, `custom_css`.

```bash
curl -X PUT https://api.web2wave.com/api/quizzes/custom-css \
  -H "api_key: $W2W_API_KEY" \
  -F "quiz_id=131" -F "custom_css=body { background: #000; }"
```

---

### DELETE /quizzes/{quizId} + /quizzes/{quizId}/restore

Soft-delete / restore.

---

### POST /project-files/upload — Upload Asset

Upload an image, background, Lottie, or any other static file to the project's
file store. The returned `url` can be pasted into any block's `src` /
`background_image` / `image` field, or saved into `screens.json`.

| Property | Value |
|----------|-------|
| **Content-Type** | `multipart/form-data` |
| **Size limit** | 100 MB per file |
| **Auth** | same `api_key` header |

**Form fields:**

| Field | Required | Notes |
|-------|----------|-------|
| `file` | yes | Binary file content |
| `path` | no  | Subfolder (e.g. `assets/images`, `quiz/onboarding`). Defaults to project root. |

**Response (200):**
```json
{
  "url": "https://cdn.web2wave.com/projects/78/assets/images/hero.png",
  "filename": "hero.png",
  "path": "assets/images/hero.png"
}
```

**Error statuses:**

| Status | Cause |
|--------|-------|
| 401 | Bad/missing `api_key` |
| 422 | File type not allowed |
| 500 | Upload failed (retry) |

**curl:**
```bash
curl -X POST https://api.web2wave.com/api/project-files/upload \
  -H "api_key: $W2W_API_KEY" \
  -F "file=@hero.png" \
  -F "path=assets/images"
```

**Via the skill:**
```bash
W2W_API_KEY=xxx python scripts/upload.py --path assets/images hero.png bg.jpg
# Prints one https:// URL per line — paste into your screens JSON.
```

See `scripts/upload.py` for a stdlib-only reference implementation.

---

## Error Shape

```json
{ "error": 1, "error_msg": "The selected quiz id is invalid." }
```

| Status | Cause |
|--------|-------|
| 422 | Validation (bad quiz_id, missing fields) |
| 401 | Bad/missing `api_key` header |
| 404 | Quiz not found |

---

## Full Import Flow

For a brand-new quiz:

1. `POST /quizzes` with `name`, `slug`, `paywall_id` → get `quiz.id`
2. `PUT /quizzes/screens` with `quiz_id` + JSON-stringified screens
3. `POST /quizzes/versions` with `quiz_id` to publish

For updating an existing quiz:

1. `GET /quizzes` → find `quiz.id` by slug
2. `PUT /quizzes/screens`
3. `POST /quizzes/versions`

See `scripts/import.py` for a reference implementation.
