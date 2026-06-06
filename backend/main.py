from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import Response
import uvicorn
from huffman import compress_text, decompress_bytes

app = FastAPI(title="Huffman Compression API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/compress")
async def compress_file(file: UploadFile = File(...)):
    if not file.filename.endswith(".txt"):
        raise HTTPException(status_code=400, detail="Only .txt files are supported.")

    content = await file.read()
    try:
        text = content.decode("utf-8")
    except UnicodeDecodeError:
        raise HTTPException(status_code=400, detail="File must be UTF-8 encoded text.")

    if len(text.strip()) == 0:
        raise HTTPException(status_code=400, detail="File is empty.")

    result = compress_text(text)
    return result

@app.post("/decompress")
async def decompress_file(file: UploadFile = File(...)):
    if not file.filename.endswith(".huff"):
        raise HTTPException(status_code=400, detail="Only .huff files are supported.")

    data = await file.read()
    try:
        recovered = decompress_bytes(bytes(data))
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Decompression failed: {str(e)}")

    return Response(
        content=recovered.encode("utf-8"),
        media_type="text/plain",
        headers={"Content-Disposition": "attachment; filename=recovered.txt"}
    )

@app.get("/")
def root():
    return {"message": "Huffman Compression API is running."}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)