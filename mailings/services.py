from django.utils import timezone
from django.core.mail import send_mail

from config import settings
from mailings.models import Mailing, MailingAttempt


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
            return False, [], 'Недопустимое время отправки рассылки.'

        message_about_send_error = []
        recipients = list(mailing.recipients.all())

        if len(recipients) == 0:
            return False, [], f'В списке получателей отсутствуют клиенты.'

        for recipient in recipients:

            try:
                send_mail(
                    subject=mailing.message.topic_letter,
                    message=mailing.message.body_letter,
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[recipient.email],
                )

                MailingAttempt.objects.create(
                    attempt_time = datetime_now,
                    status = MailingAttempt.STATUS_SUCCESS,
                    server_response = 'Ok',
                    mailing = mailing

                )
                print(f'Успешная отправка рассылки клиенту: {recipient.email}')
            except Exception as e:

                MailingAttempt.objects.create(
                    attempt_time = datetime_now,
                    status = MailingAttempt.STATUS_FAILED,
                    server_response = str(e),
                    mailing = mailing
                )

                print(f'Ошибка отправки рассылки клиенту: {recipient.email}')
                message_about_send_error.append(f'Ошибка отправки рассылки клиенту: {recipient.email}')


        if len(recipients) > 0 and len(message_about_send_error) == 0:
            return True, message_about_send_error, (
                f'Рассылка направлена успешно. Количество неотправленных писем составляет {len(message_about_send_error)}'
            )

        elif len(message_about_send_error) < len(recipients):
            return True, message_about_send_error, (
                f'Рассылка направлена частично успешно. Количество неотправленных писем составляет {len(message_about_send_error)}'
            )

        elif len(message_about_send_error) == len(recipients):
            return False, message_about_send_error, (
                f'Рассылка не направлена, количество неотправленных писем составляет {len(message_about_send_error)}'
                )


    @staticmethod
    def off_mailing(mailing):
        mailing.status = Mailing.STATUS_COMPLETED
        mailing.save()
        return f'Рассылка переведена в завершенную стадию.'
