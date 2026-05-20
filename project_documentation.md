# Online Course Registration System - Comprehensive Project Guide

Welcome to the definitive architecture and implementation guide for the Online Course Registration System. This document explains every folder, component, backend file, and data flow from basics to advanced levels.

---

## 1. Complete Architecture Diagram

The system follows a modern **Client-Server Architecture**:

`Angular 21 (Frontend)` ↔ `HTTP REST API (JSON)` ↔ `Flask (Backend)` ↔ `SQLAlchemy (ORM)` ↔ `MySQL Database`

### Step-by-Step Data Flow
1. **User Interaction**: A student fills out the registration form in the Angular UI (`StudentRegister` component).
2. **Service Layer**: The component calls the `StudentService` (`student.ts`), which uses `HttpClient` to send a POST request.
3. **Backend Route**: The Flask app receives the request at `/api/register` defined in `student_routes.py`.
4. **Controller Logic**: The route passes data to `register_student()` in `student_controller.py`, which validates passwords and emails.
5. **Database Model**: A new `Student` object is instantiated using `student_model.py`.
6. **Persistence**: `db.session.commit()` saves the record to the `students` table in the MySQL database via SQLAlchemy.

---

## 2. Frontend: Angular Architecture

The frontend is built with **Angular 21** using **Standalone Components** (no `app.module.ts`).

### Key Folders
- `/src/app/components`: Reusable UI components (e.g., `application-apply`, `document-upload`, `chatbot`).
- `/src/app/services`: Angular Services responsible for API communication.
- `/src/app/student` & `/src/app/admin`: Page-level components that act as views for specific routes.
- `/src/app/auth`: Login and Registration pages.
- `/src/app/shared/guards`: Route guards to protect URLs from unauthorized access.

### Important Concepts
- **Standalone Components**: Every component has `standalone: true` and directly imports its dependencies (like `CommonModule` and `FormsModule`).
- **Routing**: `app.routes.ts` maps URLs to Components. It uses the `AuthGuard` to block non-logged-in users from accessing the dashboard.
- **State Updates & Observables**: We use `rxjs` Observables to handle asynchronous API responses.
- **Local Storage**: The `cams_user` key in `localStorage` stores the authenticated user's ID, email, and role (student/admin).

---

## 3. Backend: Flask Architecture

The backend is a **Python Flask REST API**.

### Key Folders
- `/controllers`: Contains the core business logic (e.g., `student_controller.py`, `course_controller.py`).
- `/models`: Defines the database schema using SQLAlchemy ORM (e.g., `student_model.py`).
- `/routes`: Flask Blueprints that define the URL endpoints and map them to controller functions.
- `/database`: Contains `db.py`, initializing the SQLAlchemy instance.
- `/uploads`: Directory where student documents and generated PDFs are saved.

### Authentication
We use a customized session-based approach integrated with frontend `localStorage`. 
- **Admin Login**: Hardcoded securely as `admin` and `Admin@123` in `auth_controller.py` to prevent unauthorized admin creation.
- **Student Login**: Validates email and password against the database. Returns a JSON object containing the user's role and ID.

---

## 4. Database Schema (MySQL)

### Tables
1. **`students`**: Stores personal details (name, email, phone) and educational background (10th/12th percentages, boards).
2. **`admins`**: Stores administrative credentials.
3. **`courses`**: Stores available courses, instructors, fees, and seat limits.
4. **`document_uploads`**: Stores file names and links them to a specific `student_id` using a **Foreign Key**.
5. **`course_registrations`**: Links a `student_id` to a `course_id`. Contains the `registration_status` (Pending/Approved/Rejected) and Admin `remarks`.

---

## 5. Workflows Explained

### A. Document Upload Flow
1. Student accesses the `DocumentUpload` component.
2. They select a file and type (e.g., "ID Proof").
3. The component sends a `multipart/form-data` request to `/api/documents/upload`.
4. The backend (`document_controller.py`) saves the file to the `/uploads` folder and records the filename in the database.
5. Once all 5 required documents are uploaded, the frontend unlocks the "Submit Documents" button. Clicking this updates the `document_submission_status` to "Submitted".

### B. Course Registration Flow
1. Student views available courses in `ApplicationApply`.
2. Clicking "Enroll" sends a POST request with `student_id` and `course_id` to `/api/applications`.
3. The backend creates a `CourseRegistration` record with a status of `Pending`.
4. The UI immediately updates to show a "Registered Courses" table, preventing duplicate registrations.

### C. Admin Approval Flow
1. Admin views the `StudentDetails` page.
2. They review the student's education percentages and uploaded files.
3. Admin clicks "Approve". This sends a PUT request to `/api/applications/<id>` with `registration_status: 'Approved'`.
4. The UI hides the Approve/Reject buttons and shows an "Approved Successfully" banner.

---

## 6. Advanced Features

### Automated PDF Generation
- **Library**: `reportlab` (Python).
- **Trigger**: When an Admin approves a registration, or when a student requests a download, the `/api/applications/<id>/pdf` route is hit.
- **Logic**: `course_registration_controller.py` generates an "Official Offer Letter" on the fly. It fetches the student's name, course details, and prints an "Authorized Administrator Signature" at the bottom. The PDF is returned as a binary stream to the browser.

### AI Chatbot Integration
- **Frontend**: A custom `ChatbotComponent` fixed to the bottom right of the screen.
- **Backend**: The `/api/chatbot/ask` route processes the text.
- **Logic**: Uses smart keyword matching and direct SQLAlchemy database queries to fetch live course details (fees, duration) and return contextual answers to the student without needing paid external APIs.

---
*Generated by Antigravity AI*
