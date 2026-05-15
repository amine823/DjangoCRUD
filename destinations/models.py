from django.db import models

class Destination(models.Model):
    TYPE_CHOICES = [
        ('family', 'Family'),
        ('romantique', 'Romantic'),
        ('aventure', 'Adventure'),
        ('plage', 'Beach'),
        ('culture', 'Culture'),
    ]
    
    nom = models.CharField(max_length=255)
    pays = models.CharField(max_length=100)
    description = models.TextField()
    prix_depart = models.DecimalField(max_digits=10, decimal_places=2)
    type_voyage = models.CharField(max_length=20, choices=TYPE_CHOICES)
    image = models.CharField(max_length=255)
    promotion = models.BooleanField(default=False)
    pourcentage_promo = models.IntegerField(default=0)
    date_creation = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.nom
    
    def prix_final(self):
        if self.promotion and self.pourcentage_promo > 0:
            return self.prix_depart * (1 - self.pourcentage_promo / 100)
        return self.prix_depart
    
    class Meta:
        ordering = ['-date_creation']