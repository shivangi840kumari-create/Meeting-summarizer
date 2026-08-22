from .upload import router as upload_router
from .summary import router as summary_router

# Export both routers
__all__ = ['upload_router', 'summary_router']