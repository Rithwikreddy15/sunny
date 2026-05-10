import { Component } from '@angular/core';
import { ApplicationApply } from '../../components/application-apply/application-apply';

@Component({
  selector: 'app-student-apply-course-page',
  standalone: true,
  imports: [ApplicationApply],
  template: `<app-application-apply></app-application-apply>`
})
export class StudentApplyCoursePage {}
