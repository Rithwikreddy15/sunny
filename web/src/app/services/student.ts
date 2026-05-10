import { Injectable } from '@angular/core';

import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})

export class StudentService {

  baseUrl = 'http://127.0.0.1:5000';

  constructor(private http: HttpClient) {}

  // REGISTER
  registerStudent(data: any) {

    return this.http.post(
      `${this.baseUrl}/register`,
      data
    );

  }

  // GET ALL STUDENTS
  getStudents() {

    return this.http.get(
      `${this.baseUrl}/students`
    );

  }

  // SEARCH STUDENTS
  searchStudents(query: string) {

    return this.http.get(
      `${this.baseUrl}/students/search?q=${encodeURIComponent(query)}`
    );

  }

  // GET STUDENT BY ID
  getStudentById(studentId: number) {

    return this.http.get(
      `${this.baseUrl}/students/${studentId}`
    );

  }

  // UPDATE STUDENT
  updateStudent(studentId: number, data: any) {

    return this.http.put(
      `${this.baseUrl}/students/${studentId}`,
      data
    );

  }

  // DELETE STUDENT
  deleteStudent(studentId: number) {

    return this.http.delete(
      `${this.baseUrl}/students/${studentId}`
    );

  }
}