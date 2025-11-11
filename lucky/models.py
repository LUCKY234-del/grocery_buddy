from django.db import models
from django.contrib.auth.models import User
from django.utils.text import slugify

class Task(models.Model):
    """
    A Grocery List item model that belongs to a specific user.
    """
    # Relation to User
    user = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name='tasks',
        verbose_name='Owner'
    )
    
    # Core Item Details
    title = models.CharField(
        max_length=200,
        help_text="Enter the name of the grocery item"
    )
    
    # New Field: Price (REQUIRED FIX)
    price = models.DecimalField(
        max_digits=6, 
        decimal_places=2, 
        default=0.00,
        help_text="Expected price per item or total price",
        null=True,  # Allows existing database entries to be updated without breaking
        blank=True
    )

    # Quantity/Notes
    quantity = models.PositiveIntegerField(
        default=1,
        help_text="How many items to buy"
    )
    notes = models.TextField(
        blank=True,
        null=True,
        help_text="Additional notes about the item"
    )
    
    # Status and Time
    complete = models.BooleanField(
        default=False,
        help_text="Check if item has been purchased"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Slug
    slug = models.SlugField(
        max_length=250,
        blank=True
    )

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Grocery Item'
        verbose_name_plural = 'Grocery Items'
        # Ensure users can't have duplicate item names
        unique_together = ['user', 'title']

    def save(self, *args, **kwargs):
        """
        Override save method to automatically generate slug
        and ensure title is properly formatted
        """
        # Capitalize the first letter of each word in title
        self.title = self.title.title()
        
        # Generate slug if not provided
        if not self.slug:
            self.slug = slugify(self.title)
            
        super().save(*args, **kwargs)

    def __str__(self):
        """
        Returns a string representation of the task including user ownership.
        """
        return f"{self.title} ({self.user.username})"

    @property
    def status(self):
        """
        Returns the current status of the item
        """
        return "Purchased" if self.complete else "Not Purchased"

    def toggle_status(self):
        """
        Toggles the completion status of the item
        """
        self.complete = not self.complete
        self.save()