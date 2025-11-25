import unittest
import os
from app.transcriber.service import TranscriberService

class TestTranscriber(unittest.TestCase):

    def test_model_download_location(self):
        """
        اختبار هل يتم تحميل ملف الموديل داخل مجلد models/ ؟
        """
        print("\nTesting Custom Model Download Path...")
        
        # نستخدم tiny لأنه صغير (حوالي 70MB)
        model_name = "tiny"
        service = TranscriberService(model_size=model_name)
        
        # حساب المسار المتوقع للملف
        current_dir = os.path.dirname(os.path.abspath(__file__))
        # tests/ -> root
        project_root = os.path.dirname(current_dir)
        models_dir = os.path.join(project_root, "models")
        
        # اسم ملف الموديل في Whisper عادة يكون بهذه الصيغة (مثلاً tiny.pt)
        expected_model_path = os.path.join(models_dir, f"{model_name}.pt")
        
        print(f"Checking for file: {expected_model_path}")
        
        # التحقق من وجود الملف
        self.assertTrue(os.path.exists(expected_model_path), "Model file was not found in 'models/' folder!")
        print("✅ Model found in custom folder.")

    def test_transcribe_functionality(self):
        """اختبار عملية التحويل نفسها"""
        service = TranscriberService(model_size="tiny")
        self.assertIsNotNone(service.model)

if __name__ == '__main__':
    unittest.main()