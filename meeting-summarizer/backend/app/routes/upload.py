from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import uuid
import shutil
from datetime import datetime
from app.services.transcription import TranscriptionService
from app.services.summarization import SummarizationService
from app.config import config
from app.models import UploadResponse, ProcessedMeeting

router = APIRouter()
transcription_service = TranscriptionService()
summarization_service = SummarizationService()

@router.post("/upload", response_model=UploadResponse)
async def upload_audio(file: UploadFile = File(...)):
    """
    Upload and process meeting audio file
    """
    try:
        print(f"📁 Received file: {file.filename}")
        print(f"📊 File size: {file.size if hasattr(file, 'size') else 'Unknown'}")
        
        # Validate file extension
        file_extension = os.path.splitext(file.filename)[1].lower()
        print(f"📝 File extension: {file_extension}")
        
        if file_extension not in config.ALLOWED_EXTENSIONS:
            print(f"❌ Invalid extension: {file_extension}")
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file format. Allowed: {', '.join(config.ALLOWED_EXTENSIONS)}"
            )
        
        # Generate unique file ID
        file_id = str(uuid.uuid4())
        file_path = os.path.join(config.UPLOAD_DIR, f"{file_id}_{file.filename}")
        print(f"💾 Saving to: {file_path}")
        
        # Create upload directory if it doesn't exist
        try:
            os.makedirs(config.UPLOAD_DIR, exist_ok=True)
            print(f"📁 Upload directory ready: {config.UPLOAD_DIR}")
        except Exception as e:
            print(f"❌ Failed to create upload directory: {str(e)}")
            raise HTTPException(status_code=500, detail=f"Failed to create upload directory: {str(e)}")
        
        # Save file
        try:
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
            print(f"✅ File saved successfully")
        except Exception as e:
            print(f"❌ Failed to save file: {str(e)}")
            raise HTTPException(status_code=500, detail=f"Failed to save file: {str(e)}")
        
        try:
            # Step 1: Transcribe
            print("🎙️ Starting transcription...")
            transcript = await transcription_service.transcribe(file_path)
            print(f"✅ Transcription complete: {len(transcript)} characters")
            
            # Step 2: Generate short summary
            print("📝 Generating short summary...")
            short_summary = await summarization_service.generate_short_summary(transcript)
            print(f"✅ Short summary generated: {len(short_summary)} characters")
            
            # Step 3: Generate structured summary
            print("📊 Generating structured summary...")
            summary = await summarization_service.generate_summary(transcript)
            print(f"✅ Structured summary generated")
            print(f"   - Decisions: {len(summary.decisions)}")
            print(f"   - Action Items: {len(summary.action_items)}")
            print(f"   - Discussion Points: {len(summary.discussion_points)}")
            print(f"   - Next Steps: {len(summary.next_steps)}")
            
            # Clean up
            if os.path.exists(file_path):
                os.remove(file_path)
                print("🧹 Temporary file cleaned up")
            
            # Create ProcessedMeeting object
            processed_meeting = ProcessedMeeting(
                id=file_id,
                filename=file.filename,
                transcript=transcript,
                short_summary=short_summary,
                summary=summary,
                created_at=datetime.now()
            )
            
            # Store in database
            try:
                from app.routes.summary import store_meeting
                store_meeting(processed_meeting)
                print("💾 Meeting stored in database")
            except ImportError:
                print("⚠️ Summary routes not found, skipping storage")
            except Exception as e:
                print(f"⚠️ Failed to store meeting: {str(e)}")
            
            # Return response
            print("✅ Upload complete!")
            return UploadResponse(
                status="success",
                file_id=file_id,
                transcript=transcript,
                short_summary=short_summary,
                summary=summary
            )
            
        except Exception as e:
                print("🔥 PROCESSING ERROR:", repr(e))
                if os.path.exists(file_path):
                    os.remove(file_path)
                raise HTTPException(
                    status_code=500,
                    detail=f"Processing failed: {str(e)}"
                )
    except HTTPException:
        raise
    except Exception as e:
        print(f"❌ Upload failed: {str(e)}")
        import traceback
        traceback.print_exc()
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")