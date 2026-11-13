# hello-git-demo

Git practice repository — ใช้ฝึก `git` / GitHub workflow (branch, merge, resolve conflicts)

## ไฟล์ในโปรเจกต์

| ไฟล์ | คำอธิบาย |
| --- | --- |
| `README.md` | เอกสารโปรเจกต์ (ไฟล์นี้) |
| `hello.py` | สคริปต์ Python ทักทาย |
| `index.html` | หน้าหลัก รวมลิงก์ไปหน้า test |
| `test1.html` | หน้าทดสอบที่ 1 |
| `test2.html` | หน้าทดสอบที่ 2 |
| `test3.html` | หน้าทดสอบที่ 3 |

## วิธีรัน

```bash
python hello.py
```

เปิด `index.html` ในเบราว์เซอร์เพื่อดูหน้าตัวอย่าง

## ตัวอย่าง workflow

```bash
git checkout -b feature/test-page
# แก้ไฟล์ test1.html
git add test1.html
git commit -m "Resolve merge conflicts"
git push -u origin feature/test-page
```

## License

MIT
