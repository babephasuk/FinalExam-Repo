from flask import Flask, render_template, request, redirect, url_for
from pymongo import MongoClient
from bson.objectid import ObjectId
import os

app = Flask(__name__)

# MongoDB Connection
# ใช้ชื่อ service 'db' จาก docker-compose.yml ในการเชื่อมต่อ
app.config["MONGO_URI"] = os.environ.get("MONGO_URI", "mongodb://db:27017/finalexam")
mongo = MongoClient(app.config["MONGO_URI"])
db = mongo.finalexam
references = db.references

# Landing Page
@app.route('/')
def index():
    # ข้อมูลสำหรับหน้าแรก (สามารถแก้ไขได้ตามต้องการ)
    github_url = "https://github.com/babephasuk/FinalExam-Repo"  # เปลี่ยนเป็น GitHub ของคุณ
    student_name = "พีระภัทร์ ผาสุข"
    student_id = "67130039"
    
    return render_template('index.html', name=student_name, student_id=student_id, github_url=github_url)

# About Page (Static)
@app.route('/about')
def about():
    # ข้อมูลสำหรับหน้า about (สามารถแก้ไขได้ตามต้องการ)
    student_name = "ชื่อ-นามสกุล"
    student_id = "รหัสนักศึกษา"
    
    return render_template('about.html', name=student_name, student_id=student_id)

# My Research Page (แสดงข้อมูล static + ดึง reference จาก DB)
@app.route('/myresearch')
def myresearch():
    # ข้อมูลสรุปงานวิจัย (Static Content)
    research_summary = """
        โครงการวิจัยของข้าพเจ้าคือ "การพัฒนาและปรับปรุงประสิทธิภาพระบบรู้จำเสียงพูดภาษาไทยสำหรับ
การประชุมในสำนักงานศาลยุติธรรมโดยใช้แบบจำลอง Whisper" มีเป้าหมายเพื่อเพิ่มประสิทธิภาพของระบบรู้จำเสียงพูดอัตโนมัติ (ASR) ให้สามารถใช้งานได้จริงในบริบทเฉพาะทางด้านกฎหมาย โดยจะมุ่งเน้นไปที่การลดข้อผิดพลาดในการถอดเสียงคำศัพท์เฉพาะทาง ซึ่งมีความแตกต่างจากคำศัพท์ทั่วไปที่ระบบ ASR ส่วนใหญ่ถูกฝึกฝนมา
แนวทางหลักของงานวิจัยคือ การใช้เทคนิคการปรับปรุงโมเดล (Fine-tuning) กับโมเดล Whisper ซึ่งเป็นโมเดลที่ทันสมัยและมีความสามารถสูงอยู่แล้ว เพื่อให้โมเดลสามารถเรียนรู้และทำความเข้าใจคำศัพท์ที่ใช้ในการประชุมของสำนักงานศาลยุติธรรมได้ดียิ่งขึ้น
ผลที่คาดว่าจะได้รับคือ ระบบ ASR ที่มีความแม่นยำสูงขึ้น ซึ่งจะสามารถนำมาช่วยในกระบวนการจัดทำรายงานการประชุมให้มีความถูกต้องและรวดเร็วกว่าการใช้โมเดลต้นฉบับ อันจะนำไปสู่การเพิ่มประสิทธิภาพการทำงานของบุคลากรในสำนักงานศาลยุติธรรม
    """
    
    # ดึงข้อมูลอ้างอิงทั้งหมดจาก MongoDB
    all_references = list(references.find())
    
    # ข้อมูลสำหรับ footer
    student_name = "ชื่อ-นามสกุล"
    student_id = "รหัสนักศึกษา"
    
    return render_template('myresearch.html', 
                           research_summary=research_summary, 
                           references=all_references,
                           name=student_name,
                           student_id=student_id)

# Reference CRUD Page (Add/Edit/Delete)
@app.route('/reference', methods=['GET', 'POST'])
def reference_crud():
    if request.method == 'POST':
        action = request.form.get('action')
        if action == 'add':
            title = request.form.get('title')
            pdf_link = request.form.get('pdf_link')
            if title and pdf_link:
                references.insert_one({"title": title, "pdf_link": pdf_link})
        elif action == 'edit':
            ref_id = request.form.get('ref_id')
            title = request.form.get('title')
            pdf_link = request.form.get('pdf_link')
            if ref_id and title and pdf_link:
                references.update_one({"_id": ObjectId(ref_id)}, {"$set": {"title": title, "pdf_link": pdf_link}})
        elif action == 'delete':
            ref_id = request.form.get('ref_id')
            if ref_id:
                references.delete_one({"_id": ObjectId(ref_id)})
        return redirect(url_for('reference_crud'))

    # GET request
    all_references = list(references.find())
    
    # ข้อมูลสำหรับ footer
    student_name = "ชื่อ-นามสกุล"
    student_id = "รหัสนักศึกษา"

    return render_template('reference.html', 
                           references=all_references, 
                           name=student_name, 
                           student_id=student_id)

if __name__ == '__main__':
    # รันบน port 5000 ภายใน Docker Container
    # Debug=True เพื่อให้ Flask reload ตัวเองอัตโนมัติเมื่อมีการแก้ไขโค้ด
    app.run(host='0.0.0.0', port=5000, debug=True)