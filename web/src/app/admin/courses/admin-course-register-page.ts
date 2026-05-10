import { Component } from '@angular/core';
import { CourseRegister } from '../../components/course-register/course-register';

@Component({
  selector: 'app-admin-course-register-page',
  standalone: true,
  imports: [CourseRegister],
  template: `<app-course-register></app-course-register>`
})
export class AdminCourseRegisterPage {}
