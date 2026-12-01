import json
from django.http import HttpResponse
from rest_framework import viewsets, permissions, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import (
    BookingRequest,
    ContentBlock,
    Project,
    ProjectImage,
    ContactMessage,
    FAQ,
    Service,
    SiteSettings,
    AdminNotification,
    DeviceToken,
    ChatInteractionLog,
)
from .serializers import (
    BookingRequestSerializer,
    ContentBlockSerializer,
    ProjectSerializer,
    ProjectImageSerializer,
    ContactMessageSerializer,
    FAQSerializer,
    ServiceSerializer,
    SiteSettingsSerializer,
    AdminNotificationSerializer,
    DeviceTokenSerializer,
    ChatInteractionLogSerializer,
)

class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user and request.user.is_staff


class SiteSettingsView(APIView):
    permission_classes = [IsAdminOrReadOnly]

    def get(self, request):
        settings = SiteSettings.load()
        serializer = SiteSettingsSerializer(settings, context={'request': request})
        return Response(serializer.data)

    def put(self, request):
        settings = SiteSettings.load()
        serializer = SiteSettingsSerializer(
            settings, data=request.data, partial=True, context={'request': request}
        )
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all().order_by('sort_order', '-created_at')
    serializer_class = ProjectSerializer
    permission_classes = [IsAdminOrReadOnly]

    def _handle_images(self, project, request):
        # 1. Handle deleted images if requested
        delete_ids = request.data.get('delete_image_ids')
        if delete_ids:
            if isinstance(delete_ids, str):
                try:
                    delete_ids = json.loads(delete_ids)
                except Exception:
                    delete_ids = [
                        int(i.strip())
                        for i in delete_ids.split(',')
                        if i.strip().isdigit()
                    ]
            if isinstance(delete_ids, (list, tuple)):
                ProjectImage.objects.filter(project=project, id__in=delete_ids).delete()

        # 2. Handle multiple uploaded images (e.g. from 'images' or 'uploaded_images')
        new_files = request.FILES.getlist('images') or request.FILES.getlist(
            'uploaded_images'
        )
        if new_files:
            current_order = project.images.count()
            for idx, file_obj in enumerate(new_files):
                ProjectImage.objects.create(
                    project=project,
                    image=file_obj,
                    order=current_order + idx,
                )

    def perform_create(self, serializer):
        project = serializer.save()
        self._handle_images(project, self.request)

    def perform_update(self, serializer):
        project = serializer.save()
        self._handle_images(project, self.request)

    @action(detail=True, methods=['post'], url_path='delete-image')
    def delete_image(self, request, pk=None):
        project = self.get_object()
        image_id = request.data.get('image_id')
        if not image_id:
            return Response(
                {'error': 'image_id is required'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        try:
            img = project.images.get(id=image_id)
            img.delete()
            return Response({'status': 'deleted', 'id': image_id})
        except ProjectImage.DoesNotExist:
            return Response(
                {'error': 'Image not found in this project'},
                status=status.HTTP_404_NOT_FOUND,
            )


class ContactMessageViewSet(viewsets.ModelViewSet):
    queryset = ContactMessage.objects.all().order_by('-created_at')
    serializer_class = ContactMessageSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]


class FAQViewSet(viewsets.ModelViewSet):
    queryset = FAQ.objects.all()
    serializer_class = FAQSerializer
    permission_classes = [IsAdminOrReadOnly]


class BookingRequestViewSet(viewsets.ModelViewSet):
    queryset = BookingRequest.objects.all()
    serializer_class = BookingRequestSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]


class ServiceViewSet(viewsets.ModelViewSet):
    queryset = Service.objects.all().order_by('sort_order', 'id')
    serializer_class = ServiceSerializer
    permission_classes = [IsAdminOrReadOnly]


class ContentBlockViewSet(viewsets.ModelViewSet):
    queryset = ContentBlock.objects.all()
    serializer_class = ContentBlockSerializer
    permission_classes = [IsAdminOrReadOnly]


class AdminNotificationViewSet(viewsets.ModelViewSet):
    queryset = AdminNotification.objects.all().order_by('-created_at')
    serializer_class = AdminNotificationSerializer
    permission_classes = [permissions.IsAdminUser]

    @action(detail=False, methods=['get'])
    def unread(self, request):
        unread_qs = self.queryset.filter(is_read=False)
        serializer = self.get_serializer(unread_qs, many=True)
        return Response(serializer.data)

    @action(detail=False, methods=['post'], url_path='mark-all-read')
    def mark_all_read(self, request):
        AdminNotification.objects.filter(is_read=False).update(is_read=True)
        return Response({'status': 'all notifications marked as read'})


class DeviceTokenViewSet(viewsets.ModelViewSet):
    queryset = DeviceToken.objects.all()
    serializer_class = DeviceTokenSerializer
    permission_classes = [permissions.AllowAny]

    def create(self, request, *args, **kwargs):
        token = request.data.get('token')
        device_type = request.data.get('device_type', 'android')
        if not token:
            return Response({'error': 'token is required'}, status=status.HTTP_400_BAD_REQUEST)
        obj, created = DeviceToken.objects.update_or_create(
            token=token,
            defaults={'device_type': device_type}
        )
        serializer = self.get_serializer(obj)
        return Response(serializer.data, status=status.HTTP_201_CREATED if created else status.HTTP_200_OK)


class ChatInteractionLogViewSet(viewsets.ModelViewSet):
    queryset = ChatInteractionLog.objects.all().order_by('-created_at')
    serializer_class = ChatInteractionLogSerializer

    def get_permissions(self):
        if self.request.method == 'POST':
            return [permissions.AllowAny()]
        return [permissions.IsAdminUser()]

    @action(detail=False, methods=['get'], url_path='export-jsonl')
    def export_jsonl(self, request):
        system_prompt = (
            "You are Ark, the official AI assistant of InnovationArk (innovationark.co / innovationark.com), "
            "a digital product studio operating from Dhaka and Rangpur, Bangladesh, serving clients globally."
        )
        rows = self.queryset.filter(approved_for_training=True).order_by('created_at')
        lines = []
        for item in rows:
            target_reply = item.corrected_reply.strip() or item.assistant_reply.strip()
            record = {
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": item.user_message.strip()},
                    {"role": "assistant", "content": target_reply},
                ]
            }
            lines.append(json.dumps(record, ensure_ascii=False))
        content = "\n".join(lines) + ("\n" if lines else "")
        resp = HttpResponse(content, content_type="application/x-ndjson; charset=utf-8")
        resp["Content-Disposition"] = 'attachment; filename="ark_ai_chat_logs.jsonl"'
        return resp

