from django.utils import timezone
from django.core.mail import send_mail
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

    @staticmethod
    def send_mailing(mailing):
        datetime_now = timezone.now()

        if not mailing.start_time < datetime_now < mailing.end_time:
            return False, 'Недопустимое время отправки рассылки.'

        failed_count = 0
        for recipient in mailing.recipients.all():

            try:
                send_mail(
                    subject=mailing.message.topic_letter,
                    message=mailing.message.body_letter,
                    from_email='example@example.ru',
                    recipient_list=[recipient.email],
                )
                print(f'Успешная отправка рассылки клиенту: {recipient.email}')
            except Exception as e:
                print(f'ошибка отправки рассылки клиенту: {recipient.email}')
                failed_count += 1
        return True, f'Рассылка направлена успешно, количество неотправленных писем составляет {failed_count}'