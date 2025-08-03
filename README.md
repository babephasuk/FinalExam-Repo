เว็บไซต์นี้ถูกพัฒนาขึ้นเพื่อเป็นส่วนหนึ่งของการสอบปลายภาคในรายวิชา CT519 CloudComputing. โปรเจกต์นี้แสดงให้เห็นถึงความสามารถในการประยุกต์ใช้เทคโนโลยีสมัยใหม่ ได้แก่ Docker, Docker Compose, AWS EC2, และ Cloudflare เพื่อสร้างและ Deploy เว็บแอปพลิเคชันอย่างครบวงจร

## ข้อมูลนักศึกษา

* **ชื่อ-นามสกุล:** [นายพีระภัทร์ ผาสุข]
* **รหัสนักศึกษา:** [67130039]
* **GitHub Repository:** https://github.com/babephasuk/FinalExam-Repo

## สถาปัตยกรรมของระบบ

สถาปัตยกรรมของระบบถูกออกแบบมาเพื่อให้มีความยืดหยุ่นและมีประสิทธิภาพสูง โดยใช้ Docker เพื่อสร้างสภาพแวดล้อมที่สอดคล้องกัน และใช้ AWS EC2 เป็น Cloud Server โดยมี Cloudflare เป็นตัวกลางในการจัดการ DNS และ SSL/TLS

**โครงสร้าง:**
```

Internet ---\> Cloudflare (DNS/SSL) ---\> AWS EC2 (Elastic IP) ---\> Docker Containers
|--\> Web Service (Flask)
|--\> DB Service (MongoDB)

```

## แนวทางการดำเนินการ

1.  **การพัฒนาและทดสอบบน Local:**
    * สร้างเว็บไซต์ด้วย Python Flask Framework เพื่อทำหน้าที่เป็น Web Application.
    * ใช้ MongoDB เป็นฐานข้อมูลสำหรับจัดเก็บข้อมูลรายการอ้างอิง.
    * สร้างไฟล์ `Dockerfile` และ `docker-compose.yml` เพื่อกำหนดสภาพแวดล้อมการทำงานของทั้ง Web และ DB Service.
    * ทดสอบการทำงานของเว็บไซต์ทั้งหมดบนเครื่อง Local ด้วย Docker Compose (`docker compose up`) เพื่อให้แน่ใจว่าระบบทำงานได้ถูกต้องก่อนนำไป Deploy.

2.  **การ Deploy บน AWS EC2:**
    * สร้าง AWS EC2 Instance (Ubuntu Server) และกำหนดค่า Security Group ให้เปิด Port 80 และ 443.
    * สร้างและเชื่อมโยง Elastic IP เข้ากับ EC2 Instance เพื่อให้มี Static IP Address.
    * ติดตั้ง Docker และ Docker Compose บน EC2 Instance.
    * Clone Source Code ทั้งหมดจาก GitHub Repository นี้มายัง EC2.
    * สั่งรันโปรเจกต์ด้วยคำสั่ง `docker compose up -d --build`.

3.  **การตั้งค่า DNS และ SSL/TLS ด้วย Cloudflare:**
    * ใน Cloudflare Dashboard ของโดเมนหลัก `[babephasuk.online]`, เพิ่ม DNS A Record ใหม่สำหรับ Subdomain `FinalExam`.
        * **Name:** `FinalExam`
        * **Content:** Elastic IP Address ของ AWS EC2 Instance.
    * ตั้งค่า SSL/TLS Encryption Mode ใน Cloudflare เป็น `Flexible` เพื่อให้สามารถเชื่อมต่อไปยัง EC2 ได้อย่างราบรื่น.

## วิธีการใช้งาน

### **การรันโปรเจกต์ (Local Development)**

1.  ตรวจสอบว่าได้ติดตั้ง Docker Desktop แล้ว
2.  Clone Repository นี้: `git clone https://github.com/babephasuk/FinalExam-Repo`
3.  เข้าไปในโฟลเดอร์โปรเจกต์: `cd FinalExam`
4.  สั่งรัน Docker Compose: `docker compose up -d --build`
5.  เข้าใช้งานเว็บไซต์ที่: `http://localhost:8000`

### **หน้าเว็บที่สำคัญ**

* **หน้าหลัก (`/`)**: แสดงข้อมูลนักศึกษาและเมนูหลัก
* **เกี่ยวกับฉัน (`/about`)**: แสดงรูปภาพและรายละเอียดส่วนตัว
* **งานวิจัยของฉัน (`/myresearch`)**: แสดงแนวทางงานวิจัยและรายการอ้างอิงที่ดึงมาจากฐานข้อมูล
* **จัดการข้อมูลอ้างอิง (`/reference`)**: หน้าสำหรับเพิ่ม/แก้ไข/ลบรายการอ้างอิงในฐานข้อมูล

---
```