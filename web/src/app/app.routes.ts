import { Routes } from '@angular/router';
import { StudentDetails } from './components/student-details/student-details';
import { CourseEdit } from './components/course-edit/course-edit';
import { authGuard } from './core/guards/auth.guard';
import { roleGuard } from './core/guards/role.guard';
import { PublicLayout } from './layouts/public-layout/public-layout';
import { PortalLayout } from './layouts/portal-layout/portal-layout';
import { LandingPage } from './shared/pages/landing-page/landing-page';
import { StudentLoginPage } from './auth/student-login-page/student-login-page';
import { StudentRegisterPage } from './auth/student-register-page/student-register-page';
import { AdminLoginPage } from './auth/admin-login-page/admin-login-page';
import { StudentDashboard } from './student/dashboard/student-dashboard';
import { StudentApplyCoursePage } from './student/apply-course/student-apply-course-page';
import { StudentApplicationsPage } from './student/applications/student-applications-page';
import { StudentDocumentsPage } from './student/documents/student-documents-page';
import { StudentDropCoursePage } from './student/drop-course/student-drop-course-page';
import { StudentPaymentsPage } from './student/payments/student-payments-page';
import { AdminDashboard } from './admin/dashboard/admin-dashboard';
import { AdminStudentsPage } from './admin/students/admin-students-page';
import { AdminCoursesPage } from './admin/courses/admin-courses-page';
import { AdminCourseRegisterPage } from './admin/courses/admin-course-register-page';
import { AdminApplicationsPage } from './admin/applications/admin-applications-page';
import { AdminDropRequestsPage } from './admin/drop-requests/admin-drop-requests-page';
import { AdminPaymentVerificationsPage } from './admin/payment-verifications/admin-payment-verifications-page';
import { AdminReportsPage } from './admin/reports/admin-reports-page';

export const routes: Routes = [
  {
    path: '',
    component: PublicLayout,
    children: [
      { path: '', component: LandingPage },
      { path: 'student/login', component: StudentLoginPage },
      { path: 'student/register', component: StudentRegisterPage },
      { path: 'admin/login', component: AdminLoginPage }
    ]
  },
  {
    path: 'student',
    component: PortalLayout,
    canActivate: [authGuard, roleGuard('student')],
    children: [
      { path: 'dashboard', component: StudentDashboard },
      { path: 'apply-course', component: StudentApplyCoursePage },
      { path: 'applications', component: StudentApplicationsPage },
      { path: 'payments', component: StudentPaymentsPage },
      { path: 'documents', component: StudentDocumentsPage },
      { path: 'drop-course', component: StudentDropCoursePage },
      { path: '', redirectTo: 'dashboard', pathMatch: 'full' }
    ]
  },
  {
    path: 'admin',
    component: PortalLayout,
    canActivate: [authGuard, roleGuard('admin')],
    children: [
      { path: 'dashboard', component: AdminDashboard },
      { path: 'students', component: AdminStudentsPage },
      { path: 'courses', component: AdminCoursesPage },
      { path: 'courses/register', component: AdminCourseRegisterPage },
      { path: 'applications', component: AdminApplicationsPage },
      { path: 'payment-verifications', component: AdminPaymentVerificationsPage },
      { path: 'drop-requests', component: AdminDropRequestsPage },
      { path: 'reports', component: AdminReportsPage },
      { path: 'courses/edit/:id', component: CourseEdit },
      { path: 'students/:id', component: StudentDetails },
      { path: '', redirectTo: 'dashboard', pathMatch: 'full' }
    ]
  },
  {
    path: 'login/student',
    redirectTo: 'student/login'
  },
  {
    path: 'login/admin',
    redirectTo: 'admin/login'
  },
  {
    path: 'students',
    redirectTo: 'admin/students'
  },
  {
    path: 'students/:id',
    redirectTo: 'admin/students/:id'
  },
  {
    path: 'courses',
    redirectTo: 'admin/courses'
  },
  {
    path: 'courses/register',
    redirectTo: 'admin/courses/register'
  },
  {
    path: 'courses/edit/:id',
    redirectTo: 'admin/courses/edit/:id'
  },
  {
    path: 'applications',
    redirectTo: 'admin/applications'
  },
  {
    path: 'applications/apply',
    redirectTo: 'student/apply-course'
  },
  {
    path: 'documents',
    redirectTo: 'student/documents'
  },
  {
    path: 'dashboard',
    redirectTo: 'admin/dashboard'
  },
  {
    path: 'logout',
    redirectTo: '/'
  },
  {
    path: '**',
    redirectTo: ''
  }
];
