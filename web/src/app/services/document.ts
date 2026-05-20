import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Injectable({
  providedIn: 'root'
})
export class DocumentService {
  baseUrl = 'http://127.0.0.1:5000';

  constructor(private http: HttpClient) { }

  uploadDocument(formData: FormData) {
    return this.http.post(`${this.baseUrl}/documents/upload`, formData);
  }

  getStudentDocuments(studentId: number) {
    return this.http.get(`${this.baseUrl}/students/${studentId}/documents`);
  }
}
