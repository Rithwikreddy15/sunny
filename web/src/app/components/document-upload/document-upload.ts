import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';

import { StudentService } from '../../services/student';
import { DocumentService } from '../../services/document';

@Component({
  selector: 'app-document-upload',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './document-upload.html',
  styleUrl: './document-upload.css'
})
export class DocumentUpload implements OnInit {
  students: any[] = [];
  documents: any[] = [];
  selectedFile: File | null = null;

  formData: any = {
    student_id: '',
    document_type: ''
  };

  documentTypes = ['Aadhaar', '10th Memo', '12th Memo', 'Photo', 'Signature'];

  constructor(
    private studentService: StudentService,
    private documentService: DocumentService
  ) {}

  ngOnInit(): void {
    this.studentService.getStudents().subscribe({
      next: (res: any) => this.students = Array.isArray(res) ? res : []
    });
  }

  onFileChange(event: any) {
    this.selectedFile = event.target.files?.[0] || null;
  }

  onStudentChange() {
    const id = Number(this.formData.student_id);
    if (!id) {
      this.documents = [];
      return;
    }

    this.documentService.getStudentDocuments(id).subscribe({
      next: (res: any) => this.documents = Array.isArray(res) ? res : [],
      error: () => this.documents = []
    });
  }

  upload() {
    if (!this.selectedFile) {
      alert('Please select a file');
      return;
    }

    const payload = new FormData();
    payload.append('student_id', this.formData.student_id);
    payload.append('document_type', this.formData.document_type);
    payload.append('file', this.selectedFile);

    this.documentService.uploadDocument(payload).subscribe({
      next: (response: any) => {
        alert(response.message);
        this.selectedFile = null;
        this.onStudentChange();
      },
      error: (error) => {
        alert(error.error?.message || 'Upload failed');
      }
    });
  }
}
