# Docs Reviewer

A document review platform that allows users to access and consume video courses and document attachments with progress tracking.

Deploy: [https://docs-reviewer.onrender.com](https://docs-reviewer.onrender.com/)

## Setup & Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd docs-reviewer
```

### Local Development

#### Backend Setup

1. Create a Python virtual environment:
```bash
cd backend
python -m venv venv
source venv/bin/activate 
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

#### Frontend Setup

1. Install dependencies:
```bash
cd frontend
npm install
```

#### Local development

1. Launch docker:
```bash
docker compose up
```

2. Start the development server:
```bash
npm run dev
```

3. Seed db:
```bash
npm run seed
```

The application will be available at `http://localhost:3000`

## Database Schema

### Entity Relationship Diagram

```
Users (1) ──────────── (N) AssignedCourses
  │                          │
  │                          └─────── (1) Courses (1) ──────── (N) Contents
  │                                                                    │
  └──────────────────────── (N) Consumptions ◄─────────────────────┘
  │
  └──────────────────────── (N) CourseConsumptions ◄─────── (1) AssignedCourses

Contents (1) ──────────── (N) Attachments
Contents (1) ──────────── (1) Videos
```

### Users Table
Stores user account information and authentication tokens.

| Field | Type | Description |
|-------|------|-------------|
| `user_id` | Integer (PK) | Primary key, auto-incremented |
| `name` | String(255) | User's full name |
| `email` | String(255) | Unique email address for login |
| `password` | String(255) | Hashed password (nullable, for future use) |
| `role` | String(50) | User role: `admin`, `instructor`, or `student` |
| `magic_token` | String(255) | Token for passwordless email login |
| `magic_token_expiry` | DateTime | Expiration timestamp for magic token (24 hours) |
| `created_at` | DateTime | Account creation timestamp |
| `updated_at` | DateTime | Last update timestamp |

### Courses Table
Stores course information and metadata.

| Field | Type | Description |
|-------|------|-------------|
| `course_id` | Integer (PK) | Primary key, auto-incremented |
| `title` | String(255) | Course title |
| `description` | Text | Course description and details |
| `video_id` | Integer (FK) | Optional reference to a featured video |
| `created_at` | DateTime | Course creation timestamp |
| `updated_at` | DateTime | Last update timestamp |

### Contents Table
Stores individual learning materials within courses.

| Field | Type | Description |
|-------|------|-------------|
| `content_id` | Integer (PK) | Primary key, auto-incremented |
| `course_id` | Integer (FK) | Foreign key to Courses table |
| `title` | String(255) | Content title (e.g., "Module 1: Introduction") |
| `type` | String(50) | Content type: `video` or `document` |

### Videos Table
Stores video content information.

| Field | Type | Description |
|-------|------|-------------|
| `video_id` | Integer (PK) | Primary key, auto-incremented |
| `content_id` | Integer (FK) | Foreign key to Contents table |
| `url` | String(500) | Video URL or path |
| `filename` | String(255) | Original video filename |

### Attachments Table
Stores downloadable document attachments.

| Field | Type | Description |
|-------|------|-------------|
| `attachment_id` | Integer (PK) | Primary key, auto-incremented |
| `content_id` | Integer (FK) | Foreign key to Contents table |
| `filename` | String(255) | Original document filename |
| `url` | String(500) | Document URL or download path |
| `mime_type` | String(100) | MIME type (e.g., `application/pdf`) |

### AssignedCourses Table
Links users to courses with visibility settings.

| Field | Type | Description |
|-------|------|-------------|
| `assigned_course_id` | Integer (PK) | Primary key, auto-incremented |
| `user_id` | Integer (FK) | Foreign key to Users table |
| `course_id` | Integer (FK) | Foreign key to Courses table |
| `visible` | Boolean | Whether course is visible to user (default: `true`) |
| **Constraint** | | Unique constraint on `(user_id, course_id)` |

### Consumption Table
Tracks individual content consumption per user with progress.

| Field | Type | Description |
|-------|------|-------------|
| `consumption_id` | Integer (PK) | Primary key, auto-incremented |
| `course_consumption_id` | Integer (FK) | Optional reference to CourseConsumption |
| `user_id` | Integer (FK) | Foreign key to Users table |
| `content_id` | Integer (FK) | Foreign key to Contents table |
| `start_ts` | DateTime | Timestamp when user started consuming content |
| `last_seen_ts` | DateTime | Last time user viewed the content |
| `completed_ts` | DateTime | Timestamp when content was marked complete |
| `progress_percent` | Float | Completion percentage (0-100) |
| **Constraint** | | Unique constraint on `(user_id, content_id)` |

### CourseConsumption Table
Tracks overall course progress per user.

| Field | Type | Description |
|-------|------|-------------|
| `course_consumption_id` | Integer (PK) | Primary key, auto-incremented |
| `user_id` | Integer (FK) | Foreign key to Users table |
| `assigned_course_id` | Integer (FK) | Foreign key to AssignedCourses table |
| `start_ts` | DateTime | Timestamp when user started the course |
| `completed_ts` | DateTime | Timestamp when course was completed |
| `progress_percent` | Float | Overall course completion percentage (0-100) |
| **Constraint** | | Unique constraint on `(user_id, assigned_course_id)` |
