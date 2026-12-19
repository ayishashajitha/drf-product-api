from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import Product, Tag

User = get_user_model()


class UserSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username"]


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ["id", "name"]


# A basic serializer: we define every field ourselves
class ProductBasicSerializer(serializers.Serializer):
    id = serializers.IntegerField()
    name = serializers.CharField()
    price = serializers.IntegerField()


# ModelSerializer: it builds the fields from the model automatically
class ProductSerializer(serializers.HyperlinkedModelSerializer):
    url = serializers.HyperlinkedIdentityField(view_name="product-detail")
    sale_price = serializers.SerializerMethodField()
    owner = UserSummarySerializer(read_only=True)
    tags = TagSerializer(many=True, read_only=True)

    class Meta:
        model = Product
        fields = ["url", "id", "name", "desc", "price", "offer", "sale_price", "owner", "is_public", "tags"]

    def get_sale_price(self, product):
        if product.offer:
            return round(product.price * 0.9, 2)
        return product.price

    def validate_name(self, value):
        existing = Product.objects.filter(name__iexact=value)
        if self.instance is not None:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise serializers.ValidationError("A product with this name already exists.")
        return value

    def create(self, validated_data):
        return Product.objects.create(**validated_data)

    def update(self, instance, validated_data):
        instance.name = validated_data.get("name", instance.name)
        instance.desc = validated_data.get("desc", instance.desc)
        instance.price = validated_data.get("price", instance.price)
        instance.offer = validated_data.get("offer", instance.offer)
        instance.is_public = validated_data.get("is_public", instance.is_public)
        instance.save()
        return instance
