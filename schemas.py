from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Addresses(BaseModel):
    user_id: int
    address_line1: str
    address_line2: Optional[str]=None
    city: str
    state: Optional[str]=None
    postal_code: str
    country: str
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadAddresses(BaseModel):
    user_id: int
    address_line1: str
    address_line2: Optional[str]=None
    city: str
    state: Optional[str]=None
    postal_code: str
    country: str
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: str
    description: Optional[str]=None
    parent_category_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    name: str
    description: Optional[str]=None
    parent_category_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: int
    product_id: int
    quantity: int
    unit_price: float
    created_at_dt: Optional[Any]=None


class ReadOrderItems(BaseModel):
    order_id: int
    product_id: int
    quantity: int
    unit_price: float
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: int
    shipping_address_id: Optional[Union[int, float]]=None
    total_amount: float
    payment_method: Optional[str]=None
    payment_status: Optional[str]=None
    order_status: Optional[str]=None
    tracking_number: Optional[str]=None
    estimated_delivery_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: int
    shipping_address_id: Optional[Union[int, float]]=None
    total_amount: float
    payment_method: Optional[str]=None
    payment_status: Optional[str]=None
    order_status: Optional[str]=None
    tracking_number: Optional[str]=None
    estimated_delivery_date_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: str
    description: Optional[str]=None
    price: float
    discount_price: Optional[float]=None
    category_id: Optional[Union[int, float]]=None
    stock_quantity: Optional[Union[int, float]]=None
    image_urls: Optional[str]=None
    average_rating: Optional[float]=None
    review_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    name: str
    description: Optional[str]=None
    price: float
    discount_price: Optional[float]=None
    category_id: Optional[Union[int, float]]=None
    stock_quantity: Optional[Union[int, float]]=None
    image_urls: Optional[str]=None
    average_rating: Optional[float]=None
    review_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Promotions(BaseModel):
    title: str
    description: Optional[str]=None
    banner_image_url: Optional[str]=None
    target_url: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadPromotions(BaseModel):
    title: str
    description: Optional[str]=None
    banner_image_url: Optional[str]=None
    target_url: Optional[str]=None
    start_date_dt: Optional[Any]=None
    end_date_dt: Optional[Any]=None
    is_active: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    product_id: int
    user_id: int
    order_item_id: Optional[Union[int, float]]=None
    rating: int
    review_text: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    product_id: int
    user_id: int
    order_item_id: Optional[Union[int, float]]=None
    rating: int
    review_text: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class UserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    profile_picture_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadUserProfiles(BaseModel):
    user_id: int
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    profile_picture_url: Optional[str]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WishlistItems(BaseModel):
    wishlist_id: int
    product_id: int
    created_at_dt: Optional[Any]=None


class ReadWishlistItems(BaseModel):
    wishlist_id: int
    product_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Wishlists(BaseModel):
    user_id: int
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadWishlists(BaseModel):
    user_id: int
    name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    discount_price: Optional[Any]=None
    category_id: Optional[int]=None
    stock_quantity: Optional[int]=None
    image_urls: Optional[str]=None
    average_rating: Optional[Any]=None
    review_count: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=255)
    description: Optional[str]=None
    price: Any = Field(...)
    discount_price: Optional[Any]=None
    category_id: Optional[int]=None
    stock_quantity: Optional[int]=None
    image_urls: Optional[str]=None
    average_rating: Optional[Any]=None
    review_count: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAddresses(BaseModel):
    user_id: int = Field(...)
    address_line1: str = Field(..., max_length=255)
    address_line2: Optional[str]=None
    city: str = Field(..., max_length=100)
    state: Optional[str]=None
    postal_code: str = Field(..., max_length=20)
    country: str = Field(..., max_length=100)
    is_default: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPromotions(BaseModel):
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    banner_image_url: Optional[str]=None
    target_url: Optional[str]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPromotionsId(BaseModel):
    id: str = Field(..., max_length=100)
    title: str = Field(..., max_length=255)
    description: Optional[str]=None
    banner_image_url: Optional[str]=None
    target_url: Optional[str]=None
    start_date_dt: Optional[str]=None
    end_date_dt: Optional[str]=None
    is_active: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    parent_category_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    parent_category_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWishlists(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWishlistsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUserProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    profile_picture_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUserProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    full_name: Optional[str]=None
    phone_number: Optional[str]=None
    profile_picture_url: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrderItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    order_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Union[int, float] = Field(...)
    unit_price: Any = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Union[int, float] = Field(...)
    shipping_address_id: Optional[Union[int, float]]=None
    total_amount: Any = Field(...)
    payment_method: Optional[str]=None
    payment_status: Optional[str]=None
    order_status: Optional[str]=None
    tracking_number: Optional[str]=None
    estimated_delivery_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    shipping_address_id: Optional[Union[int, float]]=None
    total_amount: Any = Field(...)
    payment_method: Optional[str]=None
    payment_status: Optional[str]=None
    order_status: Optional[str]=None
    tracking_number: Optional[str]=None
    estimated_delivery_date_dt: Optional[str]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWishlistItems(BaseModel):
    wishlist_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWishlistItemsId(BaseModel):
    id: str = Field(..., max_length=100)
    wishlist_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutAddressesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    address_line1: str = Field(..., max_length=255)
    address_line2: Optional[str]=None
    city: str = Field(..., max_length=100)
    state: Optional[str]=None
    postal_code: str = Field(..., max_length=20)
    country: str = Field(..., max_length=100)
    is_default: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    product_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    order_item_id: Optional[Union[int, float]]=None
    rating: Union[int, float] = Field(...)
    review_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: str = Field(..., max_length=100)
    product_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    order_item_id: Optional[Union[int, float]]=None
    rating: Union[int, float] = Field(...)
    review_text: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAddressesIdQueryParams(BaseModel):
    """Query parameter validation for get_addresses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPromotionsIdQueryParams(BaseModel):
    """Query parameter validation for get_promotions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePromotionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_promotions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWishlistsIdQueryParams(BaseModel):
    """Query parameter validation for get_wishlists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWishlistsIdQueryParams(BaseModel):
    """Query parameter validation for delete_wishlists_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUserProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_user_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrderItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWishlistItemsIdQueryParams(BaseModel):
    """Query parameter validation for get_wishlist_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWishlistItemsIdQueryParams(BaseModel):
    """Query parameter validation for delete_wishlist_items_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAddressesIdQueryParams(BaseModel):
    """Query parameter validation for delete_addresses_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
