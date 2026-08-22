from fastapi import APIRouter, HTTPException, Depends
from fastapi.responses import JSONResponse
from typing import List, Optional
from datetime import datetime
import json
import os

from app.models import ProcessedMeeting, MeetingSummary
from app.schemas import MeetingResponse, SummarySchema, ActionItemSchema

router = APIRouter()

# In-memory storage for demo purposes
# In production, use a database
meetings_db = {}

# Dependency to get meeting by ID
async def get_meeting(meeting_id: str):
    """Retrieve meeting from storage"""
    if meeting_id not in meetings_db:
        raise HTTPException(status_code=404, detail="Meeting not found")
    return meetings_db[meeting_id]

@router.get("/meetings/{meeting_id}", response_model=ProcessedMeeting)
async def get_meeting_summary(meeting_id: str):
    """
    Get a specific meeting summary by ID
    """
    try:
        meeting = await get_meeting(meeting_id)
        return meeting
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve meeting: {str(e)}")

@router.get("/meetings", response_model=List[ProcessedMeeting])
async def get_all_meetings(
    limit: Optional[int] = 10,
    skip: Optional[int] = 0
):
    """
    Get all meetings with pagination
    """
    try:
        meetings = list(meetings_db.values())
        # Sort by created_at descending
        meetings.sort(key=lambda x: x.created_at, reverse=True)
        return meetings[skip:skip + limit]
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to retrieve meetings: {str(e)}")

@router.delete("/meetings/{meeting_id}")
async def delete_meeting(meeting_id: str):
    """
    Delete a meeting by ID
    """
    try:
        if meeting_id not in meetings_db:
            raise HTTPException(status_code=404, detail="Meeting not found")
        
        # Delete from database
        del meetings_db[meeting_id]
        
        return JSONResponse(
            status_code=200,
            content={"status": "success", "message": f"Meeting {meeting_id} deleted successfully"}
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete meeting: {str(e)}")

@router.post("/meetings/{meeting_id}/export/json")
async def export_meeting_json(meeting_id: str):
    """
    Export meeting summary as JSON
    """
    try:
        meeting = await get_meeting(meeting_id)
        
        # Convert to JSON
        export_data = {
            "id": meeting.id,
            "filename": meeting.filename,
            "created_at": meeting.created_at.isoformat(),
            "transcript": meeting.transcript,
            "short_summary": meeting.short_summary,
            "summary": {
                "decisions": meeting.summary.decisions,
                "action_items": [
                    {
                        "task": item.task,
                        "assignee": item.assignee,
                        "deadline": item.deadline
                    }
                    for item in meeting.summary.action_items
                ],
                "discussion_points": meeting.summary.discussion_points,
                "next_steps": meeting.summary.next_steps
            }
        }
        
        return JSONResponse(
            status_code=200,
            content={
                "status": "success",
                "data": export_data,
                "filename": f"meeting_summary_{meeting_id}.json"
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to export meeting: {str(e)}")

@router.post("/meetings/{meeting_id}/export/markdown")
async def export_meeting_markdown(meeting_id: str):
    """
    Export meeting summary as Markdown
    """
    try:
        meeting = await get_meeting(meeting_id)
        
        # Generate Markdown
        markdown = f"""
# Meeting Summary

**Filename:** {meeting.filename}  
**Date:** {meeting.created_at.strftime('%Y-%m-%d %H:%M:%S')}  
**Meeting ID:** {meeting.id}

---

## 📝 Quick Summary

{meeting.short_summary}

---

## ✅ Key Decisions

"""
        for decision in meeting.summary.decisions:
            markdown += f"- {decision}\n"
        
        markdown += "\n---\n\n## 📋 Action Items\n\n"
        
        if meeting.summary.action_items:
            markdown += "| Task | Assignee | Deadline |\n"
            markdown += "|------|----------|----------|\n"
            for item in meeting.summary.action_items:
                markdown += f"| {item.task} | {item.assignee or 'Unassigned'} | {item.deadline or 'Not specified'} |\n"
        else:
            markdown += "No action items identified.\n"
        
        markdown += "\n---\n\n## 💬 Key Discussion Points\n\n"
        
        for point in meeting.summary.discussion_points:
            markdown += f"- {point}\n"
        
        markdown += "\n---\n\n## 🚀 Next Steps\n\n"
        
        for step in meeting.summary.next_steps:
            markdown += f"- {step}\n"
        
        markdown += f"\n---\n\n## 📄 Full Transcript\n\n```\n{meeting.transcript}\n```\n"
        
        return JSONResponse(
            status_code=200,
            content={
                "status": "success",
                "data": markdown,
                "filename": f"meeting_summary_{meeting_id}.md"
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to export meeting: {str(e)}")

@router.post("/meetings/{meeting_id}/export/pdf")
async def export_meeting_pdf(meeting_id: str):
    """
    Export meeting summary as PDF (uses HTML to PDF conversion)
    Note: In production, use a library like reportlab or weasyprint
    """
    try:
        meeting = await get_meeting(meeting_id)
        
        # Generate HTML for PDF
        html_content = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <meta charset="UTF-8">
            <title>Meeting Summary</title>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 40px; }}
                h1 {{ color: #667eea; }}
                h2 {{ color: #764ba2; margin-top: 30px; }}
                .header {{ border-bottom: 2px solid #667eea; padding-bottom: 10px; }}
                .metadata {{ color: #666; margin: 20px 0; }}
                .summary-box {{ background: #f8f9fa; padding: 15px; border-radius: 8px; border-left: 4px solid #667eea; }}
                ul {{ list-style-type: disc; padding-left: 20px; }}
                li {{ margin: 8px 0; }}
                table {{ border-collapse: collapse; width: 100%; margin: 15px 0; }}
                th, td {{ border: 1px solid #ddd; padding: 8px; text-align: left; }}
                th {{ background: #667eea; color: white; }}
                .transcript {{ background: #f5f5f5; padding: 15px; border-radius: 8px; white-space: pre-wrap; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h1>📊 Meeting Summary</h1>
                <div class="metadata">
                    <strong>File:</strong> {meeting.filename}<br>
                    <strong>Date:</strong> {meeting.created_at.strftime('%Y-%m-%d %H:%M:%S')}
                </div>
            </div>
            
            <h2>📝 Quick Summary</h2>
            <div class="summary-box">
                {meeting.short_summary}
            </div>
            
            <h2>✅ Key Decisions</h2>
            <ul>
        """
        
        for decision in meeting.summary.decisions:
            html_content += f"<li>{decision}</li>"
        
        html_content += """
            </ul>
            
            <h2>📋 Action Items</h2>
        """
        
        if meeting.summary.action_items:
            html_content += """
            <table>
                <tr>
                    <th>Task</th>
                    <th>Assignee</th>
                    <th>Deadline</th>
                </tr>
            """
            for item in meeting.summary.action_items:
                html_content += f"""
                <tr>
                    <td>{item.task}</td>
                    <td>{item.assignee or 'Unassigned'}</td>
                    <td>{item.deadline or 'Not specified'}</td>
                </tr>
                """
            html_content += "</table>"
        else:
            html_content += "<p>No action items identified.</p>"
        
        html_content += f"""
            <h2>💬 Key Discussion Points</h2>
            <ul>
        """
        
        for point in meeting.summary.discussion_points:
            html_content += f"<li>{point}</li>"
        
        html_content += """
            </ul>
            
            <h2>🚀 Next Steps</h2>
            <ul>
        """
        
        for step in meeting.summary.next_steps:
            html_content += f"<li>{step}</li>"
        
        html_content += f"""
            </ul>
            
            <h2>📄 Full Transcript</h2>
            <div class="transcript">
                {meeting.transcript}
            </div>
        </body>
        </html>
        """
        
        return JSONResponse(
            status_code=200,
            content={
                "status": "success",
                "data": html_content,
                "filename": f"meeting_summary_{meeting_id}.html"
            }
        )
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to export meeting: {str(e)}")

@router.get("/meetings/search")
async def search_meetings(
    query: str,
    limit: Optional[int] = 10
):
    """
    Search meetings by keyword in transcript or summary
    """
    try:
        results = []
        query_lower = query.lower()
        
        for meeting in meetings_db.values():
            # Search in transcript
            if query_lower in meeting.transcript.lower():
                results.append(meeting)
                continue
            
            # Search in short summary
            if query_lower in meeting.short_summary.lower():
                results.append(meeting)
                continue
            
            # Search in decisions
            for decision in meeting.summary.decisions:
                if query_lower in decision.lower():
                    results.append(meeting)
                    break
        
        # Limit results
        results = results[:limit]
        
        return JSONResponse(
            status_code=200,
            content={
                "status": "success",
                "query": query,
                "count": len(results),
                "results": [meeting.dict() for meeting in results]
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Search failed: {str(e)}")

@router.get("/meetings/stats")
async def get_meeting_stats():
    """
    Get statistics about all meetings
    """
    try:
        total_meetings = len(meetings_db)
        
        if total_meetings == 0:
            return JSONResponse(
                status_code=200,
                content={
                    "status": "success",
                    "total_meetings": 0,
                    "total_decisions": 0,
                    "total_action_items": 0,
                    "average_decision_count": 0,
                    "average_action_count": 0
                }
            )
        
        total_decisions = 0
        total_actions = 0
        
        for meeting in meetings_db.values():
            total_decisions += len(meeting.summary.decisions)
            total_actions += len(meeting.summary.action_items)
        
        return JSONResponse(
            status_code=200,
            content={
                "status": "success",
                "total_meetings": total_meetings,
                "total_decisions": total_decisions,
                "total_action_items": total_actions,
                "average_decision_count": round(total_decisions / total_meetings, 2),
                "average_action_count": round(total_actions / total_meetings, 2)
            }
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get stats: {str(e)}")

# Helper function to store meeting (called from upload route)
def store_meeting(meeting: ProcessedMeeting):
    """Store meeting in database"""
    meetings_db[meeting.id] = meeting
    return meeting