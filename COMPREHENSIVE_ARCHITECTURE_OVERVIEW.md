# Online Course Registration System - Comprehensive Architecture Overview

## 1. DATABASE MODELS & RELATIONSHIPS

### Model Definitions (Backend: `/backend/models/`)

#### **Student Model** (`student_model.py`)
```
Table: students
Primary Key: id (Integer)
Fields:
  - full_name (String, required)
  - email (String, unique, required)
  - phone (String, unique, required)
  - password (String, required)
  - gender (String)
  - date_of_birth (String)
  - address (Text)
  - city, state, pincode (String)
  - school_name_10th, board_10th, year_10th (String)
  - percentage_10th (Float, 0-100)
  - college_name_12th, board_12th, year_12th (String)
  - percentage_12th (Float, 0-100)
  - additional_qualification (String)
  - document_submission_status (String, default='Pending')
Relationships:
  - ONE Student → MANY CourseRegistration (back_populates='student', cascade delete)
  - ONE Student → MANY Document (cascade delete)
```

#### **Course Model** (`course_model.py`)
```
Table: courses
Primary Key: id (Integer)
Fields:
  - course_name (String, required)
  - department (String, required)
  - duration (String, required) e.g., "6 months"
  - fees (Float, required)
  - seats (Integer, required)
  - instructor (String, default="To Be Announced")
  - description (Text)
  - created_at (DateTime, auto-generated)
Relationships:
  - ONE Course → MANY CourseRegistration (back_populates='course', cascade delete)
```

#### **CourseRegistration Model** (`course_registration_model.py`)
```
Table: course_registrations
Primary Key: id (Integer)
Foreign Keys:
  - student_id → students.id (required)
  - course_id → courses.id (required)
Fields:
  - registration_status (String, default='Pending', valid: Pending/Approved/Rejected)
  - registration_date (DateTime, auto-generated on creation)
  - remarks (Text, admin notes when approving/rejecting)
Relationships:
  - MANY-to-ONE: Many CourseRegistration ← One Student
  - MANY-to-ONE: Many CourseRegistration ← One Course
```

#### **Document Model** (`document_model.py`)
```
Table: documents
Primary Key: id (Integer)
Foreign Key:
  - student_id → students.id (required)
Fields:
  - document_type (String, required)
    Valid types: ID Proof, Passport Photo, Previous Qualification Certificate, 10th Certificate, 12th Certificate
  - file_name (String, original filename, required)
  - file_path (String, server path, required)
  - uploaded_at (DateTime, auto-generated)
Constraints:
  - File size: max 2MB
  - File types allowed: .pdf, .jpg, .jpeg, .png
```

#### **Admin Model** (`admin_model.py`)
```
Table: admins
Primary Key: id (Integer)
Fields:
  - name (String, required)
  - email (String, unique, required)
  - password (String, required)
  - created_at (DateTime, auto-generated)
Note: Currently admin credentials are hardcoded for security:
  - Email: admin@gmail.com
  - Password: Admin@123
```

### Entity Relationship Diagram
```
Student (1) ──────────────┐
                            │ 0..*
                     CourseRegistration
                            │ 0..*
                     ╌ ─ ── ┤
Course (1) ──────────────┤
                            │
                            │ 0..*
                        Document

Student (1) ──── 0..* ──── Document
```

---

## 2. AUTHENTICATION SYSTEM

### Overview
- **Type**: Session-based with localStorage persistence
- **Frontend Storage**: Uses browser `localStorage` key `cams_user`
- **Backend**: Simple credential validation (no JWT tokens in current implementation)

### Student Login Flow
**Endpoint**: `POST /auth/student/login`  
**File**: [backend/controllers/auth_controller.py](backend/controllers/auth_controller.py#L1-L32)

1. Frontend sends: `{ email, password }`
2. Backend queries: `Student.query.filter_by(email=email).first()`
3. Validates: Plain password match (should be hashed in production)
4. Returns on success:
   ```json
   {
     "success": true,
     "message": "Student login successful",
     "user": {
       "id": <id>,
       "name": <full_name>,
       "email": <email>,
       "role": "student"
     }
   }
   ```
5. Frontend stores `cams_user` in localStorage: `JSON.stringify(user)`
6. Frontend redirects to: `/student/dashboard`

### Admin Login Flow
**Endpoint**: `POST /auth/admin/login`  
**File**: [backend/controllers/auth_controller.py](backend/controllers/auth_controller.py#L35-L56)

1. Frontend sends: `{ email, password }`
2. Backend checks hardcoded credentials: `email == 'admin@gmail.com' && password == 'Admin@123'`
3. Returns success with `"role": "admin"`
4. Frontend stores and redirects to: `/admin/dashboard`

### Frontend Session Management
**Files**:
- [web/src/app/core/guards/auth.guard.ts](web/src/app/core/guards/auth.guard.ts) - Checks if `cams_user` exists in localStorage
- [web/src/app/core/guards/role.guard.ts](web/src/app/core/guards/role.guard.ts) - Verifies user role matches route requirement

**Auth Guard Implementation**:
```typescript
// Returns false if cams_user not in localStorage, redirects to '/'
// Essential for protecting /student and /admin routes
```

**Role Guard Implementation**:
```typescript
// Accepts parameter: roleGuard('student') or roleGuard('admin')
// Verifies user.role === allowedRole before granting access
```

### Authentication Vulnerabilities (Production Concerns)
1. **Passwords stored in plain text** (not hashed)
2. **No JWT or token expiration** (localStorage persists indefinitely)
3. **Admin credentials hardcoded** (should be database credentials)
4. **No email verification** for student registration
5. **No password reset mechanism**

---

## 3. MAIN ROUTES (Backend & Frontend)

### Backend API Routes

#### Authentication Routes
**File**: [backend/routes/auth_routes.py](backend/routes/auth_routes.py)
```
POST   /auth/student/login
POST   /auth/admin/login
```

#### Student Routes
**File**: [backend/routes/student_routes.py](backend/routes/student_routes.py)
```
POST   /register                    Create new student (registration)
GET    /students                    Get all students (with full details)
GET    /students/search?q=<query>   Search students by name/email/phone/city
GET    /students/<id>               Get single student details
PUT    /students/<id>               Update student profile
DELETE /students/<id>               Delete student account
```

#### Course Routes
**File**: [backend/routes/course_routes.py](backend/routes/course_routes.py)
```
POST   /courses                     Create new course (admin only)
GET    /courses                     Get all courses
GET    /courses/<id>                Get course details
PUT    /courses/<id>                Update course
DELETE /courses/<id>                Delete course
```

#### Course Registration Routes
**File**: [backend/routes/course_registration_routes.py](backend/routes/course_registration_routes.py)
```
POST   /registrations               Submit course registration
GET    /registrations?student_id=<id>&course_id=<id>   List registrations (filtered)
GET    /registrations/<id>          Get specific registration
PUT    /registrations/<id>          Update registration status (admin approval/rejection)
GET    /registrations/<id>/pdf      Download registration as PDF
```

#### Document Routes
**File**: [backend/routes/document_routes.py](backend/routes/document_routes.py)
```
POST   /documents/upload            Upload student document
GET    /students/<id>/documents     Get all documents for a student
```

#### Dashboard Routes
**File**: [backend/routes/dashboard_routes.py](backend/routes/dashboard_routes.py)
```
GET    /dashboard/summary           Get platform metrics (total students, courses, applications, statuses)
```

#### Report Routes
**File**: [backend/routes/report_routes.py](backend/routes/report_routes.py)
```
GET    /reports/students/csv        Export all students as CSV
GET    /reports/registrations/csv   Export all registrations as CSV
```

#### Chatbot Routes
**File**: [backend/routes/chatbot_routes.py](backend/routes/chatbot_routes.py)
```
POST   /chatbot/ask                 Submit chatbot query
```

### Frontend Routes

**File**: [web/src/app/app.routes.ts](web/src/app/app.routes.ts)

#### Public Routes (PublicLayout)
```
/                              Landing page
/student/login                 Student login form
/student/register              Student registration form
/admin/login                   Admin login form
```

#### Student Portal Routes (Protected by authGuard + roleGuard('student'))
```
/student                       Redirect to dashboard
/student/dashboard             Main dashboard (progress, cards, metrics)
/student/apply-course          Browse and enroll in courses
/student/applications          View course registrations and download PDFs
/student/documents             Upload required documents
```

#### Admin Portal Routes (Protected by authGuard + roleGuard('admin'))
```
/admin                         Redirect to dashboard
/admin/dashboard               Platform analytics with Chart.js graph
/admin/students                Student list with search/pagination
/admin/students/:id            Detailed view of student (profile + docs + registrations)
/admin/courses                 Course management (CRUD)
/admin/courses/register        Create new course
/admin/courses/edit/:id        Edit existing course
/admin/applications            List all course registrations with approval controls
/admin/reports                 Export students/registrations as CSV
```

#### Route Redirects
```
/login/student       → /student/login
/login/admin         → /admin/login
/students            → /admin/students
/students/:id        → /admin/students/:id
/courses             → /admin/courses
/courses/:id/edit    → /admin/courses/edit/:id
/applications        → /admin/applications
```

---

## 4. CORE COMPONENTS (Angular)

**Location**: [web/src/app/components/](web/src/app/components/)

### Reusable Components

| Component | File | Purpose | Inputs | Key Methods |
|-----------|------|---------|--------|-------------|
| **StudentLogin** | `student-login/student-login.ts` | Student login form | - | `login()` - calls AuthService.studentLogin() |
| **AdminLogin** | `admin-login/admin-login.ts` | Admin login form | - | `login()` - calls AuthService.adminLogin() |
| **StudentRegister** | `student-register/student-register.ts` | Student registration form | - | `register()` - validates & submits |
| **DocumentUpload** | `document-upload/document-upload.ts` | Upload ID, certificates, photos | Student ID, Document Type | `onFileChange()`, `uploadDocument()` |
| **ApplicationApply** | `application-apply/application-apply.ts` | Browse courses and enroll | - | `registerCourse()`, `getCourses()` |
| **ApplicationList** | `application-list/application-list.ts` | View registrations + download PDFs | - | `downloadPdf()`, `updateStatus()` |
| **StudentDetails** | `student-details/student-details.ts` | Admin view of student profile | Student ID (URL param) | `fetchStudentDetails()`, `updateRegistrationStatus()` |
| **CourseEdit** | `course-edit/course-edit.ts` | Admin edit course info | Course ID (URL param) | `saveCourse()` |
| **CourseList** | `course-list/course-list.ts` | Admin view all courses | - | `deleteCourse()`, `editCourse()` |
| **CourseRegister** | `course-register/course-register.ts` | Admin create new course | - | `createCourse()` |
| **StudentList** | `student-list/student-list.ts` | Admin browse all students | - | `searchStudents()`, `paginateStudents()` |
| **Dashboard** | `dashboard/dashboard.ts` | Admin/Student welcome page | - | - |
| **Chatbot** | `chatbot/chatbot.ts` | AI assistant | - | `sendMessage()`, `toggleChat()` |
| **Logout** | `logout/logout.ts` | Logout functionality | - | `logout()` - clears localStorage |

### Page Components (Features)

| Page | Location | Purpose |
|------|----------|---------|
| **StudentDashboard** | `student/dashboard/` | Shows progress (3 steps: profile→docs→register), notifications |
| **StudentApplyCoursePage** | `student/apply-course/` | Grid of available courses with "Enroll Now" buttons |
| **StudentApplicationsPage** | `student/applications/` | Table of registered courses, PDF download buttons |
| **StudentDocumentsPage** | `student/documents/` | Document upload interface |
| **AdminDashboard** | `admin/dashboard/` | Summary cards + Chart.js bar graph of metrics |
| **AdminStudentsPage** | `admin/students/` | Student list with search functionality |
| **AdminCoursesPage** | `admin/courses/` | Course management CRUD interface |
| **AdminApplicationsPage** | `admin/applications/` | Registrations with Approve/Reject buttons |
| **AdminReportsPage** | `admin/reports/` | CSV export buttons for students and registrations |

### Layout Components

| Layout | Location | Purpose |
|--------|----------|---------|
| **PublicLayout** | `layouts/public-layout/` | Header + public routes (landing, login, register) |
| **PortalLayout** | `layouts/portal-layout/` | Sidebar + top nav + role detection (student/admin specific) |

### Shared Components

| Component | Location | Purpose |
|-----------|----------|---------|
| **LandingPage** | `shared/pages/landing-page/` | Public homepage with introduction |

---

## 5. SERVICES (Angular HTTP Layer)

**Location**: [web/src/app/services/](web/src/app/services/)

### Service Architecture
All services are **Injectable** with `providedIn: 'root'` (singleton pattern)

#### AuthService (`auth.ts`)
```typescript
baseUrl = 'http://127.0.0.1:5000'

Methods:
  + studentLogin(data): POST /auth/student/login
  + adminLogin(data): POST /auth/admin/login
  + adminRegister(data): POST /auth/admin/register
```
**Usage**: Login page components call these to authenticate users

#### StudentService (`student.ts`)
```typescript
Methods:
  + registerStudent(data): POST /register
  + getStudents(): GET /students
  + searchStudents(query): GET /students/search?q=<query>
  + getStudentById(id): GET /students/<id>
  + updateStudent(id, data): PUT /students/<id>
  + deleteStudent(id): DELETE /students/<id>
```
**Usage**: Student list page, registration, student details page

#### CourseService (`course.ts`)
```typescript
Methods:
  + createCourse(data): POST /courses
  + getCourses(): GET /courses
  + getCourseById(id): GET /courses/<id>
  + updateCourse(id, data): PUT /courses/<id>
  + deleteCourse(id): DELETE /courses/<id>
```
**Usage**: Course application page, admin course management

#### DocumentService (`document.ts`)
```typescript
Methods:
  + uploadDocument(formData): POST /documents/upload
    (FormData: file, student_id, document_type)
  + getStudentDocuments(studentId): GET /students/<id>/documents
```
**Usage**: Document upload component, student details page

#### AdmissionApplicationService (`admission-application.ts`)
```typescript
Methods:
  + createApplication(data): POST /registrations
  + getApplications(studentId?): GET /registrations?student_id=<id>
  + updateApplication(id, data): PUT /registrations/<id>
  + deleteApplication(id): DELETE /registrations/<id>
  + downloadRegistrationPdf(id): GET /registrations/<id>/pdf
    (returns Blob for auto-download)
```
**Usage**: Course enrollment, application list, PDF download, approval workflow

#### DashboardService (`dashboard.ts`)
```typescript
Methods:
  + getSummary(): GET /dashboard/summary
```
**Returns**: Platform metrics (total_students, total_courses, total_applications, approved_applications, pending_registrations, rejected_registrations)

---

## 6. PDF/REPORT GENERATION

### PDF Generation (ReportLab)

**File**: [backend/controllers/course_registration_controller.py](backend/controllers/course_registration_controller.py#L1-L40)

#### Function: `generate_pdf_buffer(student, course, registration)`
```python
Purpose: Generate in-memory PDF (Offer Letter or Receipt)
Library: reportlab.pdfgen.Canvas
Page Size: Letter (8.5" x 11")

Process:
1. Create BytesIO buffer
2. Initialize Canvas with buffer
3. Draw title: "Online Course Registration System"
4. If status == 'Approved': draw "OFFER LETTER - Registration Approved"
5. Print student details (name, email, phone)
6. Print course details (name, instructor, duration, fees)
7. If approved: add signature line "Authorized Administrator Signature"
8. Save canvas and return buffer
```

#### PDF Download Endpoint
```
GET /registrations/<id>/pdf
Calls: download_registration_pdf(id)
Logic:
  1. Query CourseRegistration, Student, Course from DB
  2. Call generate_pdf_buffer(student, course, registration)
  3. Return via Flask send_file() with:
     - mimetype='application/pdf'
     - download_name=f"Registration_{id}.pdf"
```

### CSV Report Generation

**File**: [backend/controllers/report_controller.py](backend/controllers/report_controller.py)

#### Students CSV Export
```
Endpoint: GET /reports/students/csv
Function: export_students_csv()
Columns: ID, Full Name, Email, Phone, Gender, City, Status
Data: All Student records from DB
Output: CSV file attachment, filename: students_report.csv
```

#### Registrations CSV Export
```
Endpoint: GET /reports/registrations/csv
Function: export_registrations_csv()
Columns: Reg ID, Student ID, Student Name, Course ID, Course Name, Status, Date
Data: All CourseRegistration records with joins
Output: CSV file attachment, filename: registrations_report.csv
```

### Frontend PDF Download

**File**: [web/src/app/components/application-list/application-list.ts](web/src/app/components/application-list/application-list.ts#L45-L60)

```typescript
downloadPdf(registrationId: number) {
  1. Call applicationService.downloadRegistrationPdf(id)
  2. Service returns Blob (binary PDF)
  3. Create blob URL: URL.createObjectURL(blob)
  4. Create <a> element with download attribute
  5. Trigger click (browser downloads)
  6. Cleanup: URL.revokeObjectURL(url)
}
```

---

## 7. CHATBOT IMPLEMENTATION

### AI Chatbot Location & Files

**Backend**:
- Controller: [backend/controllers/chatbot_controller.py](backend/controllers/chatbot_controller.py)
- Routes: [backend/routes/chatbot_routes.py](backend/routes/chatbot_routes.py)

**Frontend**:
- Component: [web/src/app/components/chatbot/chatbot.ts](web/src/app/components/chatbot/chatbot.ts)
- Template: `chatbot.html`
- Styles: `chatbot.css`

### Chatbot Endpoint
```
POST /chatbot/ask
Request: { query: <user_message_text> }
Response: { answer: <bot_response_text> }
```

### ChatbotComponent (Frontend)
```typescript
Properties:
  - isOpen: boolean (chat window visibility)
  - query: string (current user input)
  - messages: {text, sender}[] (conversation history)
  - @ViewChild scrollContainer (auto-scroll to latest message)

Methods:
  + toggleChat(): void - Open/close chat window
  + sendMessage(): void - Post user query to backend
  + scrollToBottom(): void - Auto-scroll after new message
```

### Chatbot Intelligence (Backend)

**File**: [backend/controllers/chatbot_controller.py](backend/controllers/chatbot_controller.py)

**Method: `ask_chatbot()`**

Uses **keyword-based pattern matching** (no AI/ML models):

1. **Greeting Detection**
   - Keywords: "hello", "hi", "hey"
   - Response: Welcome message with role clarification

2. **Course & Fees Query**
   - Keywords: "course", "fee", "duration"
   - Logic: Searches Course table for matches in course_name
   - If specific course found: returns "{course} lasts {duration}, fees ${fees}, taught by {instructor}"
   - If generic query: lists first 3 courses

3. **Registration Process**
   - Keywords: "register", "apply", "process", "step"
   - Response: 3-step process explanation

4. **Application Status**
   - Keywords: "status", "pending", "approve"
   - Response: Explains Pending→Review→Approved flow

5. **Support/Contact**
   - Keywords: "contact", "support", "help"
   - Response: Contact email and response time

6. **Fallback**
   - Any unmatched query
   - Response: "I specialize in course fees, durations, registration process, and application status"

**Data Source**: Query live Course table from database (real-time course info)

**Current Limitations**:
- No external API (no paid AI services)
- No natural language processing
- No ML training
- Pattern matching only

---

## 8. FILE UPLOAD SYSTEM

### Document Upload Overview

**Endpoint**: `POST /documents/upload`  
**File**: [backend/controllers/document_controller.py](backend/controllers/document_controller.py#L14-L70)

### Upload Request Format
```
Content-Type: multipart/form-data

Fields:
  - file: <binary file>
  - student_id: <integer>
  - document_type: <string>
```

### Upload Process

1. **Input Validation**
   ```python
   Required fields: student_id, document_type, file
   Document types (whitelist):
     - ID Proof
     - Passport Photo
     - Previous Qualification Certificate
     - 10th Certificate
     - 12th Certificate
   ```

2. **File Validation**
   ```python
   Allowed extensions: .pdf, .jpg, .jpeg, .png
   Max file size: 2MB (checked via file.tell() method)
   ```

3. **Student Verification**
   ```python
   Student.query.get(student_id)
   If not found: return 404 error
   ```

4. **File Storage**
   ```python
   Directory: /backend/uploads/
   Strategy: UUID-prefixed filenames to prevent collisions
   Naming: {uuid.uuid4().hex}_{original_filename}
   Example: 5e44dbeb8a3449349932827a4b31b402_passport.pdf
   ```

5. **Database Recording**
   ```python
   Create Document record:
     - student_id: provided ID
     - document_type: provided type
     - file_name: original filename (for display)
     - file_path: full server path
     - uploaded_at: auto-timestamp
   ```

### Retrieve Student Documents

**Endpoint**: `GET /students/<id>/documents`  
**Function**: `get_student_documents(student_id)`

```python
Response: Array of documents
Example:
[
  {
    "id": 1,
    "student_id": 5,
    "document_type": "ID Proof",
    "file_name": "passport.pdf",
    "saved_filename": "5e44dbeb8a3449349932827a4b31b402_passport.pdf",
    "file_path": "/backend/uploads/5e44dbeb8a3449349932827a4b31b402_passport.pdf",
    "uploaded_at": "2026-05-11T22:01:19.123456"
  },
  ...
]
```

### Frontend Upload Implementation

**File**: [web/src/app/components/document-upload/document-upload.ts](web/src/app/components/document-upload/document-upload.ts)

```typescript
Process:
1. User selects file from file input
2. User selects document type from dropdown
3. Click "Upload" button
4. Create FormData:
   - formData.append('file', File)
   - formData.append('student_id', id)
   - formData.append('document_type', type)
5. Call documentService.uploadDocument(formData)
6. Service sends POST /documents/upload
7. On success: refresh document list and show success message
8. On error: display validation error message

File Validation (Frontend):
  - Block uploads if file > 2MB
  - Alert if invalid document type
  
UI Feature:
  - After 5 documents uploaded: "Document Submission" button is enabled
  - Students can click to mark all 5 documents as "Submitted"
```

### File Serving

**Endpoint**: `GET /uploads/<filename>`  
**Handler**: [app.py](backend/app.py#L46-L48)

```python
@app.route('/uploads/<path:filename>')
def serve_upload(filename):
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)
```
Allows browser access to uploaded files for preview/download

---

## 9. DASHBOARD DISPLAY

### Student Dashboard

**File**: [web/src/app/student/dashboard/student-dashboard.ts](web/src/app/student/dashboard/student-dashboard.ts)

**Displays**:

1. **Welcome Section**
   - Personalized greeting: "Welcome, {Student Name}!"
   - Current status message

2. **Progress Tracker (3-Step Process)**
   ```
   Step 1: Complete Your Profile ✓/✗
     - Status: Checks if percentage_10th > 0 AND percentage_12th > 0
     - Action link: Edit profile if incomplete
   
   Step 2: Upload Documents ✓/✗
     - Status: Checks if document_submission_status == 'Submitted'
     - Action link: Go to documents upload page
   
   Step 3: Register for Courses ✓/✗
     - Status: Checks if any CourseRegistration exists for student
     - Action link: Browse and enroll in courses
   ```

3. **Notification Cards**
   - Application status updates
   - Pending approvals
   - Course reminders

4. **Quick Links**
   - "Browse Courses"
   - "Upload Documents"
   - "View My Applications"

### Admin Dashboard

**File**: [web/src/app/admin/dashboard/admin-dashboard.ts](web/src/app/admin/dashboard/admin-dashboard.ts)

**Displays**:

1. **Summary Cards**
   ```
   Total Students: {count}
   Total Courses: {count}
   Total Applications: {count}
   Pending Applications: {count}
   Approved Applications: {count}
   Rejected Applications: {count}
   ```

2. **Chart.js Bar Graph**
   ```
   Title: "Platform Metrics"
   X-axis labels: 
     Students, Courses, Registrations, Pending, Approved, Rejected
   Y-axis: Count values
   Chart type: Bar chart
   Data source: GET /dashboard/summary API
   ```

3. **Quick Navigation**
   - "Manage Students"
   - "Manage Courses"
   - "Review Applications"
   - "Export Reports"

### Dashboard Data Source

**Backend Endpoint**: `GET /dashboard/summary`  
**File**: [backend/controllers/dashboard_controller.py](backend/controllers/dashboard_controller.py)

```python
Returns:
{
  "total_students": <count>,
  "total_courses": <count>,
  "total_applications": <count>,
  "approved_applications": <count>,
  "pending_registrations": <count>,
  "rejected_registrations": <count>
}
```

---

## 10. VALIDATION & SECURITY

### Password Validation

**File**: [backend/controllers/student_controller.py](backend/controllers/student_controller.py#L8-L15)

**Function**: `validate_password(password)`

```python
Requirements (all must pass):
  1. Length >= 8 characters
  2. Contains at least 1 lowercase letter [a-z]
  3. Contains at least 1 uppercase letter [A-Z]
  4. Contains at least 1 digit [0-9]
  5. Contains at least 1 special character [@$!%*?&#]

Example valid: "Student@123"
Example invalid: "password" (no uppercase, no digit, no special char)

Implementation: Python regex with re.search()
```

### Email Validation

**Function**: `validate_email(email)`

```python
Pattern: [^@]+@[^@]+\.[^@]+
Ensures: format is "something@something.something"
Example valid: "john@college.edu"
Example invalid: "john@", "johncollege.edu"
```

### Phone Validation

**Implementation**: [backend/controllers/student_controller.py](backend/controllers/student_controller.py#L47)

```python
Pattern: ^\d{10}$
Requirement: Exactly 10 digits, no letters or special characters
Example valid: "9876543210"
Example invalid: "987654321" (9 digits), "+919876543210" (prefix)
```

### Percentage Validation

**Implementation**: [backend/controllers/student_controller.py](backend/controllers/student_controller.py#L50-L53)

```python
For 10th and 12th marks:
  - Must be float convertible
  - Must be between 0 and 100 (inclusive)
Example valid: 85.5, 92.3
Example invalid: 105, -5, "abc"
```

### File Upload Validation

**File**: [backend/controllers/document_controller.py](backend/controllers/document_controller.py#L12-L50)

**Validations Performed**:

```python
1. Required fields check:
   - student_id provided
   - document_type provided
   - file provided

2. Document type whitelist:
   ALLOWED_DOCUMENT_TYPES = {
     'ID Proof',
     'Passport Photo',
     'Previous Qualification Certificate',
     '10th Certificate',
     '12th Certificate'
   }

3. File extension whitelist:
   ALLOWED_EXTENSIONS = {'pdf', 'jpg', 'jpeg', 'png'}
   Checked via: filename.rsplit('.', 1)[1].lower()

4. File size limit:
   MAX_FILE_SIZE = 2 * 1024 * 1024  (2MB)
   Checked via: file.seek(0, SEEK_END); file.tell()

5. Student existence:
   Student.query.get(student_id) must not be None
```

### Data Uniqueness Constraints

**Student Registration**: [backend/controllers/student_controller.py](backend/controllers/student_controller.py#L66-L77)

```python
1. Email uniqueness:
   existing_email = Student.query.filter_by(email=email).first()
   If exists: return 400 "Email already exists"

2. Phone uniqueness:
   existing_phone = Student.query.filter_by(phone=phone).first()
   If exists: return 400 "Phone number already exists"

3. Course registration uniqueness:
   existing = CourseRegistration.query.filter_by(
     student_id=student_id,
     course_id=course_id
   ).first()
   If exists: return 400 "Student already registered for this course"
```

### Database-Level Security

**Models**: SQLAlchemy ORM with prepared statements

```python
- SQL injection prevention: Parameterized queries
- Foreign key constraints: CASCADE delete on relationships
- Unique constraints: Email, Phone (Student model)
- NOT NULL constraints: Required fields
```

### Frontend Security Features

**File**: [web/src/app/core/guards/auth.guard.ts](web/src/app/core/guards/auth.guard.ts)

```typescript
1. Auth Guard: Blocks unauthorized access to /student and /admin routes
2. Role Guard: Verifies user.role matches route requirement
3. localStorage check: Ensures cams_user token exists before navigation
```

### Current Security Issues (Production Concerns)

1. **Plain-text passwords**: Stored without hashing (bcrypt needed)
2. **No password verification**: Uses `str ==` instead of hash comparison
3. **Admin credentials hardcoded**: Should be database credentials
4. **localStorage persistence**: No token expiration (should use JWT with expiry)
5. **No HTTPS enforcement**: Credentials sent as plain JSON
6. **No CORS restrictions**: CORS allows all origins
7. **No input sanitization**: XSS vulnerability potential
8. **No rate limiting**: Brute force attacks possible
9. **No session invalidation**: Logout doesn't validate token
10. **No audit logging**: No track of admin actions

---

## SYSTEM ARCHITECTURE SUMMARY

```
┌─────────────────────────────────────────────────────────────────┐
│                        FRONTEND (Angular 21)                    │
│  LoginPage → Service Layer → Components → Guard Protection      │
│  (/student, /admin routes with localStorage session)            │
└─────────────────────────────────────────────────────────────────┘
                           ↕ HTTP/REST
                     (http://127.0.0.1:5000)
┌─────────────────────────────────────────────────────────────────┐
│                    BACKEND (Flask Python)                       │
│  Routes → Controllers → Services/Validation → SQLAlchemy ORM   │
└─────────────────────────────────────────────────────────────────┘
                           ↕ SQL
                     (SQLAlchemy)
┌─────────────────────────────────────────────────────────────────┐
│                  DATABASE (MySQL/SQLite)                        │
│  Students ← → CourseRegistrations ← → Courses                  │
│  Students ← → Documents                                         │
│  Admins (hardcoded credentials)                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Technology Stack

| Layer | Technology | Version |
|-------|-----------|---------|
| Frontend | Angular | 21.2.0 |
| Framework (Frontend) | TypeScript | 5.9+ |
| Framework (Frontend) | RxJS | 7.8 |
| UI Framework | Bootstrap | 5.3.8 |
| Charts | Chart.js | 4.5.1 |
| Backend | Flask | 3.1.3 |
| ORM | SQLAlchemy | 2.0.49 |
| Database Driver | PyMySQL | 1.1.3 |
| PDF Generation | ReportLab | (installed in venv) |
| Authentication | Session-based + localStorage | - |
| CORS | flask-cors | 6.0.2 |

## Deployment Notes

**Backend**:
- Runs on `http://127.0.0.1:5000`
- SQLAlchemy creates tables on first run via `db.create_all()`
- File uploads stored in `/backend/uploads/` directory

**Frontend**:
- Runs on `http://localhost:4200` (ng serve)
- Angular SSR capable (Angular v21+)
- Communicates only via HTTP REST API

**Database**:
- Config in [backend/config.py](backend/config.py)
- Default: MySQL connection string (configurable)
- Tables: students, admins, courses, course_registrations, documents

---

*Last Updated: May 2026*
*Architecture Overview v1.0*
