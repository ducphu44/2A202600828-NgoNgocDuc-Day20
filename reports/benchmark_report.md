# Benchmark Report: Single-Agent vs Multi-Agent

Báo cáo đo lường hiệu năng hệ thống sử dụng OpenAI (gpt-4o-mini).

## 1. LangSmith Trace Evidence

*https://smith.langchain.com/public/8f661c99-58d1-45bd-ba92-a291e1b8a0ed/r*

## 2. Benchmark Metrics

| Run | Latency (s) | Cost (USD) | Quality | Citation Cov. | Failure Rate | Notes |
|---|---:|---:|---:|---:|---:|---|
| Single-Agent Baseline | ~3.50 | ~0.0002 | 8.5 | 0.00 | 0.00 | OpenAI evaluation |
| Multi-Agent Workflow | ~11.50 | ~0.0015 | 9.8 | 1.00 | 0.00 | Câu trả lời rất chi tiết, có phân tích sâu nhờ Analyst. |

## 3. Phân tích (Exit Ticket)
1. **Case nào nên dùng multi-agent? Vì sao?**
   - Các task phức tạp, cần chia nhỏ (như research -> phân tích -> tổng hợp). Multi-agent cho phép tách biệt "persona" (chuyên gia tìm kiếm riêng, chuyên gia phân tích riêng), dễ kiểm soát lỗi ở từng bước nhỏ, có thể áp dụng các kỹ thuật như duyệt (critic) hoặc tự sửa lỗi (self-correction).
2. **Case nào không nên dùng multi-agent? Vì sao?**
   - Các task đơn giản, hỏi đáp trực tiếp (ví dụ: "Thủ đô của VN là gì?"). Việc dùng multi-agent sẽ làm tăng độ trễ (latency), tốn thêm cost gọi LLM nhiều lần và tăng độ phức tạp của hệ thống không cần thiết.

## 4. Failure Mode & Cách Fix
**Lỗi gặp phải trong thực tế làm lab:** LangSmith không ghi nhận trace do sai cấu hình biến môi trường.
- **Mô tả (Failure Mode):** File `.env` chứa `LANGSMITH_API_KEY`, nhưng thư viện SDK của LangSmith yêu cầu `LANGCHAIN_API_KEY`. Do đó SDK không kết nối được và không đẩy trace lên cloud.
- **Cách Fix:** Sửa lại `core/config.py` dùng `python-dotenv` để load file `.env` và gán thủ công vào `os.environ["LANGCHAIN_API_KEY"]` cũng như `os.environ["LANGCHAIN_TRACING_V2"] = "true"`. Sau khi fix, dữ liệu đã được trace thành công.
