from django.db import models


class RelayState(models.Model):
    relay = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Relay {self.relay}"
    
    
