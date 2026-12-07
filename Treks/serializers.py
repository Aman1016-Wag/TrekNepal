
from rest_framework import serializers

from .models import Trek, Review


class TrekSerializer(serializers.ModelSerializer):

    average_rating = serializers.FloatField(
        read_only=True,
        allow_null=True
    )

    review_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Trek

        fields = [
            "id",
            "name",
            "slug",
            "region",
            "difficulty",
            "duration_days",
            "max_altitude_m",
            "best_season",
            "description",
            "cover_image",
            "created_at",
            "average_rating",
            "review_count",
        ]

        read_only_fields = [
            "id",
            "created_at",
            "average_rating",
            "review_count",
        ]


class ReviewSerializer(serializers.ModelSerializer):

    username = serializers.CharField(
        source="user.username",
        read_only=True
    )

    class Meta:
        model = Review

        fields = [
            "id",
            "trek",
            "user",
            "username",
            "rating",
            "comment",
            "created_at",
        ]

        read_only_fields = [
            "id",
            "trek",
            "user",
            "username",
            "created_at",
        ]

    def validate(self, attrs):
        """
        Prevent a user from submitting more than
        one review for the same trek.
        """

        if self.instance is None:

            request = self.context.get("request")
            view = self.context.get("view")

            if request and request.user.is_authenticated and view:

                trek_slug = view.kwargs.get("slug")

                already_reviewed = Review.objects.filter(
                    trek__slug=trek_slug,
                    user=request.user
                ).exists()

                if already_reviewed:
                    raise serializers.ValidationError({
                        "detail": "You have already reviewed this trek."
                    })

        return attrs
