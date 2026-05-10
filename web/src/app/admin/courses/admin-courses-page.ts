import { Component } from '@angular/core';
import { RouterLink } from '@angular/router';
import { CourseList } from '../../components/course-list/course-list';

@Component({
  selector: 'app-admin-courses-page',
  standalone: true,
  imports: [CourseList, RouterLink],
  template: `
    <div class="d-flex justify-content-end mb-3">
      <a class="btn btn-primary" routerLink="/admin/courses/register">Add Course</a>
    </div>
    <app-course-list></app-course-list>
  `
})
export class AdminCoursesPage {}
