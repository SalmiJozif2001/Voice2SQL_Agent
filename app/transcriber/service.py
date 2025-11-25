import whisper
import tempfile
import os
import torch

class TranscriberService:
    def __init__(self, model_size="base"):
        
        current_dir = os.path.dirname(os.path.abspath(__file__))
        
        project_root = os.path.dirname(os.path.dirname(current_dir))
        models_dir = os.path.join(project_root, "models")

        os.makedirs(models_dir, exist_ok=True)
        print(f"📂 Whisper Models Directory: {models_dir}")

        device = "cuda" if torch.cuda.is_available() else "cpu"
        print(f"🚀 Loading Whisper model '{model_size}' on {device}...")
        
        try:
            self.model = whisper.load_model(
                model_size, 
                device=device, 
                download_root=models_dir  
            )
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            raise e

    def transcribe(self, audio_bytes: bytes, language: str = "en") -> str:
        if not audio_bytes:
            return ""
        
        with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp_file:
            tmp_file.write(audio_bytes)
            tmp_path = tmp_file.name
        
        try:
            result = self.model.transcribe(
                tmp_path, 
                fp16=False, 
                language=language 
            )
            return result["text"].strip()
            
        except Exception as e:
            return f"Error: {str(e)}"
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)