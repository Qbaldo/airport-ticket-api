from django.contrib import admin

from .models import (
    Airport,
    Airplane,
    AirplaneType,
    Route,
    Crew,
    Flight,
    Order,
    Ticket
)


@admin.register(Airport)
class AirportAdmin(admin.ModelAdmin):

    list_display = ("iata_code", "name", "closest_big_city", "country")
    search_fields = ("iata_code", "name", "closest_big_city")
    ordering = ("country", "name")
    list_filter = ("country",)


@admin.register(Airplane)
class AirplaneAdmin(admin.ModelAdmin):
    def total_seats(self, obj):
        return obj.rows * obj.seats_in_row

    def seat_layout(self, obj):
        return f"{obj.rows} X {obj.seats_in_row}"
    list_display = ("name", "airplane_type", "seat_layout", "total_seats")
    search_fields = ("name",)
    list_filter = ("airplane_type",)


@admin.register(AirplaneType)
class AirplaneTypeAdmin(admin.ModelAdmin):
    list_display = ("manufacturer", "model")
    ordering = ("model",)
    search_fields = ("manufacturer", "model")


@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ("carrier", "source", "destination", "distance")
    search_fields = ("source__iata_code", "destination__iata_code", "carrier")
    ordering = ("carrier",)
    list_select_related = ("source", "destination")


@admin.register(Crew)
class CrewAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name")
    search_fields = ("last_name", "first_name")
    ordering = ("last_name", "first_name")


@admin.register(Flight)
class FlightAdmin(admin.ModelAdmin):
    list_display = ("route", "airplane", "departure_time", "arrival_time")
    search_fields = ("route__source__name", "route__destination__name")
    list_filter = ("departure_time", "arrival_time")
    list_select_related = ("route", "airplane")


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ("id", "created", "user")
    search_fields = ("user__username",)
    list_filter = ("created",)
    ordering = ("created",)


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    def username(self, obj):
        return obj.order.user.username

    list_display = ("id", "flight", "row", "seat", "username")
    search_fields = (
        "flight__route__source__iata_code",
        "flight__route__destination__iata_code",
        "order__user__username"
    )
    list_select_related = (
        "flight",
        "flight__route",
        "flight__route__source",
        "flight__route__destination",
        "order",
        "order__user",
    )
