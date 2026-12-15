from django.utils import timezone

from mailings.models import Mailing


class ServiceMailing:

    @staticmethod
    def update_status(mailing):
        datetime_now = timezone.now()
        new_status = Mailing.STATUS_CREATED
        if mailing.start_time < datetime_now < mailing.end_time:
            new_status = Mailing.STATUS_RUNNING
        elif mailing.end_time < datetime_now:
            new_status = Mailing.STATUS_COMPLETED
        if mailing.status != new_status:
            mailing.status = new_status
            mailing.save(update_fields=['status'])
        return mailing
