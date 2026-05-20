import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class CourseDropService {
  baseUrl = 'http://127.0.0.1:5000';

  constructor(private http: HttpClient) {}

  createDropRequest(data: any) {
    return this.http.post(`${this.baseUrl}/drop-requests`, data);
  }

  getDropRequests(studentId?: number) {
    const query = studentId ? `?student_id=${studentId}` : '';
    return this.http.get(`${this.baseUrl}/drop-requests${query}`);
  }

  reviewDropRequest(dropRequestId: number, data: any) {
    return this.http.put(`${this.baseUrl}/drop-requests/${dropRequestId}`, data);
  }
}
