import { Component } from '@angular/core';
import { StudentLogin } from '../../components/student-login/student-login';

@Component({
  selector: 'app-student-login-page',
  standalone: true,
  imports: [StudentLogin],
  template: `<app-student-login></app-student-login>`
})
export class StudentLoginPage {}
