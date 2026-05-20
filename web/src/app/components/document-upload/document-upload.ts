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

  alreadySubmitted: boolean = false;
  submissionDate: any = null;

  documentTypes = ['ID Proof', 'Passport Photo', 'Previous Qualification Certificate', '10th Certificate', '12th Certificate'];

  constructor(
    private studentService: StudentService,
    private documentService: DocumentService
  ) {}

  ngOnInit(): void {
    if (typeof window !== 'undefined') {
      const raw = window.localStorage.getItem('cams_user');
      if (raw) {
        const user = JSON.parse(raw);
        if (user.role === 'student') {
          this.formData.student_id = user.id;
          this.onStudentChange();
        }
      }
    }

    // Load for admins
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
      next: (res: any) => {
        this.documents = Array.isArray(res) ? res : [];
      },
      error: () => this.documents = []
    });

    this.studentService.getStudentById(id).subscribe({
      next: (student: any) => {
        if (student && student.document_submission_status === 'Submitted') {
          this.alreadySubmitted = true;
          // In real life we'd use a real date, fallback to now
          this.submissionDate = new Date(); 
        } else {
          this.alreadySubmitted = false;
        }
      }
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

  get allDocumentsUploaded(): boolean {
    if (!this.documents || this.documents.length === 0) return false;
    const uploadedTypes = this.documents.map(d => d.document_type);
    return this.documentTypes.every(type => uploadedTypes.includes(type));
  }

  submitDocuments() {
    if (!this.allDocumentsUploaded) {
      alert("Please upload all 5 required documents before submitting.");
      return;
    }
    this.studentService.updateStudent(this.formData.student_id, { document_submission_status: 'Submitted' }).subscribe({
      next: (res: any) => {
        alert("All required documents uploaded and submitted successfully!");
        this.alreadySubmitted = true;
        this.submissionDate = new Date();
      },
      error: () => alert("Failed to submit documents")
    });
  }
}
