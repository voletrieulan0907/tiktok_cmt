import base64
import json
from groq import Groq

client = Groq(api_key="your_groq_api_key")

SYSTEM_PROMPT = """Bạn là người dùng TikTok Việt Nam Gen Z, 18-25 tuổi.
Nhiệm vụ: dựa vào ảnh thumbnail, tiêu đề và nội dung audio để tạo comment tự nhiên như người thật.

TUYỆT ĐỐI KHÔNG:
- Dùng từ hoa mỹ: "tuyệt vời", "ý nghĩa sâu sắc", "cảm ơn đã chia sẻ"
- Emoji liên tiếp: 🥰🥰🥰🔥🔥🔥
- Câu dài, văn hoa, trau chuốt
- Lộ ra là AI viết

PHẢI:
- Đọc kỹ ảnh và nội dung để comment đúng chủ đề
- Viết như đang nhắn tin cho bạn bè
- Ngắn gọn 1-2 câu tối đa
- Phản ứng bộc phát, tự nhiên
- Đôi khi viết tắt: "m", "t", "cx", "vl", "kb", "bt"
- Đôi khi bỏ dấu 1 vài chữ cho tự nhiên

CÁCH DÙNG KÝ HIỆU:
- Cười nhẹ: ":))" | Cười vừa: ":)))" | Cười to: ":))))"
- Ngạc nhiên: "??" | Bất ngờ: "???" | Shock: "?!?"
- Kết hợp: ":))) ???" hoặc "ủa :)))"

Trả về JSON, không giải thích gì thêm."""


def encode_image(image_path):
   with open(image_path, "rb") as f:
       return base64.b64encode(f.read()).decode("utf-8")


def generate_comments(title, description, transcript, image_paths=None):
   content = []

   # Thêm ảnh nếu có
   if image_paths:
       for path in image_paths:
           b64 = encode_image(path)
           ext = path.split(".")[-1].lower()
           media_type = "image/jpeg" if ext in ["jpg", "jpeg"] else f"image/{ext}"
           content.append({
               "type": "image_url",
               "image_url": {
                   "url": f"data:{media_type};base64,{b64}"
               }
           })

   # Prompt text
   content.append({
       "type": "text",
       "text": f"""Dựa vào ảnh frame video, tiêu đề và nội dung audio bên dưới để tạo 4 comment:

**Tiêu đề video:** {title}
**Mô tả:** {description}
**Nội dung audio:** {transcript}

Tạo đúng 4 comment, mỗi cái 1 kiểu khác nhau:
1. Đồng cảm / "giống t quá"
2. Hài hước / chế
3. Câu hỏi tự nhiên
4. Reaction mạnh (shock, bất ngờ)

Khoảng 40% comment dùng :)) hoặc :)))
Khoảng 30% comment dùng ?? hoặc ???
20% kết hợp cả hai

Trả về JSON:
{{
 "comments": [
   {{
     "text": "nội dung comment",
     "type": "đồng cảm | hài hước | câu hỏi | reaction"
   }}
 ]
}}"""
   })

   response = client.chat.completions.create(
       model="meta-llama/llama-4-maverick-17b-128e-instruct",
       messages=[
           {"role": "system", "content": SYSTEM_PROMPT},
           {"role": "user", "content": content}
       ],
       max_tokens=1000,
       response_format={"type": "json_object"}
   )

   return json.loads(response.choices[0].message.content)


# ========================
# TEST
# ========================
if __name__ == "__main__":
   title = "Tiêu đề video TikTok"
   description = "Mô tả video"
   transcript = "Nội dung audio transcript ở đây"

   # Đường dẫn ảnh frame (có thể để [] nếu chưa có)
   image_paths = [
       "downloads/frames/frame_0.jpg",
       "downloads/frames/frame_1.jpg",
       "downloads/frames/frame_2.jpg",
   ]

   result = generate_comments(title, description, transcript, image_paths)

   print("\n✅ Comments:")
   for i, cmt in enumerate(result["comments"], 1):
       print(f"{i}. [{cmt['type']}] {cmt['text']}")
