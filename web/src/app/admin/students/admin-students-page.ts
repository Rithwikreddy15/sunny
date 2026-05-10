import { Component } from '@angular/core';
import { StudentList } from '../../components/student-list/student-list';

@Component({
  selector: 'app-admin-students-page',
  standalone: true,
  imports: [StudentList],
  template: `<app-student-list></app-student-list>`
})
export class AdminStudentsPage {}
