import { Component } from '@angular/core';
import { StudentRegister } from '../../components/student-register/student-register';

@Component({
  selector: 'app-student-register-page',
  standalone: true,
  imports: [StudentRegister],
  template: `<app-student-register></app-student-register>`
})
export class StudentRegisterPage {}
