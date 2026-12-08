Two things in the Canvas docs make matching endpoints tricky:
1. **`openapi-reference/openapi_courses` only covers the Courses resource** — it is currently the only page under `/services/canvas/openapi-reference/`, so modules, pages, files, assignments, etc. only exist under `/services/canvas/resources/...` (using **underscores** in the URL, e.g. `discussion_topics`, `external_tools`, `calendar_events`).
2. **A few endpoints live under less obvious resource names** — notably, announcements are fetched via **Discussion Topics** (`only_announcements=true`) rather than the Announcements endpoint, and `/users/self` is documented as `GET /api/v1/users/:id`.

Below are the exact documentation URLs (pointing directly to the endpoint anchor on `developerdocs.instructure.com`) for every endpoint our connector calls:

### CLI & Course Discovery ([cli.py](file:///c:/Users/Skink/Documents/Github%20Personal%20Projects/KTH-Agent/packages/ingestion/src/ingestion/connectors/canvas/cli.py))
- **Auth check (`GET /api/v1/users/self`)** — *Users → Show user details* (`:id` = `self`)
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/users#get-api-v1-users-id
- **List courses (`GET /api/v1/courses`)** — *Courses → List your courses*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/courses#get-api-v1-courses
  - OpenAPI: https://developerdocs.instructure.com/services/canvas/openapi-reference/openapi_courses#get-api-v1-courses

### Per-Course Surface Fetchers ([fetchers.py](file:///c:/Users/Skink/Documents/Github%20Personal%20Projects/KTH-Agent/packages/ingestion/src/ingestion/connectors/canvas/fetchers.py))
- **Course & syllabus (`GET /api/v1/courses/{cid}`)** — *Courses → Get a single course*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/courses#get-api-v1-courses-id
  - OpenAPI: https://developerdocs.instructure.com/services/canvas/openapi-reference/openapi_courses#get-api-v1-courses-id
- **Teachers & TAs (`GET /api/v1/courses/{cid}/users`)** — *Courses → List users in course*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/courses#get-api-v1-courses-course_id-users
  - OpenAPI: https://developerdocs.instructure.com/services/canvas/openapi-reference/openapi_courses#get-api-v1-courses-course_id-users
- **Modules & items (`GET /api/v1/courses/{cid}/modules?include[]=items`)** — *Modules → List modules*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/modules#get-api-v1-courses-course_id-modules
- **Front page (`GET /api/v1/courses/{cid}/front_page`)** — *Pages → Show front page*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/pages#get-api-v1-courses-course_id-front_page
- **Wiki pages (`GET /api/v1/courses/{cid}/pages/{slug}`)** — *Pages → Show page*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/pages#get-api-v1-courses-course_id-pages-url_or_id
- **Navigation tabs (`GET /api/v1/courses/{cid}/tabs`)** — *Tabs → List available tabs for a course or group*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/tabs#get-api-v1-courses-course_id-tabs
- **External LTI tools (`GET /api/v1/courses/{cid}/external_tools/{tool_id}`)** — *External Tools → Get a single external tool*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/external_tools#get-api-v1-courses-course_id-external_tools-external_tool_id
- **File metadata (`GET /api/v1/courses/{cid}/files/{fid}`)** — *Files → Get file*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/files#get-api-v1-courses-course_id-files-id
- **File download (`meta["url"]` returned by Get file)** — *Files → Download file*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/files#method.files.show
- **Assignments (`GET /api/v1/courses/{cid}/assignments`)** — *Assignments → List assignments*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/assignments#get-api-v1-courses-course_id-assignments
- **Announcements (`GET /api/v1/courses/{cid}/discussion_topics?only_announcements=true`)** — *Discussion Topics → List discussion topics*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/discussion_topics#get-api-v1-courses-course_id-discussion_topics
- **Calendar events (`GET /api/v1/calendar_events`)** — *Calendar Events → List calendar events*
  - Resources: https://developerdocs.instructure.com/services/canvas/resources/calendar_events#get-api-v1-calendar_events

