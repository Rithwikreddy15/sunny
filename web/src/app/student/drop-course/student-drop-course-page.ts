import { Component } from '@angular/core';
import { StudentDropCourse } from './student-drop-course';

@Component({
  selector: 'app-student-drop-course-page',
  standalone: true,
  imports: [StudentDropCourse],
  template: `<app-student-drop-course></app-student-drop-course>`
})
export class StudentDropCoursePage {}
