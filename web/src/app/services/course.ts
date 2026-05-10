import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class CourseService {
  baseUrl = 'http://127.0.0.1:5000';

  constructor(private http: HttpClient) {}

  createCourse(data: any) {
    return this.http.post(`${this.baseUrl}/courses`, data);
  }

  getCourses() {
    return this.http.get(`${this.baseUrl}/courses`);
  }

  getCourseById(courseId: number) {
    return this.http.get(`${this.baseUrl}/courses/${courseId}`);
  }

  updateCourse(courseId: number, data: any) {
    return this.http.put(`${this.baseUrl}/courses/${courseId}`, data);
  }

  deleteCourse(courseId: number) {
    return this.http.delete(`${this.baseUrl}/courses/${courseId}`);
  }
}
