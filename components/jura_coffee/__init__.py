"""Jura coffee machine poller (ported from the removed custom_component).

Polls RT:0000 (counters) and IC: (tray / water tank bits) over UART and
publishes into template sensors that stay declared in jura.yaml, so entity
names and ids do not change.
"""

import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import sensor, text_sensor, uart
from esphome.const import CONF_ID

DEPENDENCIES = ["uart"]
AUTO_LOAD = ["sensor", "text_sensor"]

CONF_SINGLE_ESPRESSO = "single_espresso"
CONF_DOUBLE_ESPRESSO = "double_espresso"
CONF_COFFEE = "coffee"
CONF_DOUBLE_COFFEE = "double_coffee"
CONF_CLEANINGS = "cleanings"
CONF_TRAY_STATUS = "tray_status"
CONF_TANK_STATUS = "tank_status"

jura_coffee_ns = cg.esphome_ns.namespace("jura_coffee")
JuraCoffee = jura_coffee_ns.class_(
    "JuraCoffee", cg.PollingComponent, uart.UARTDevice
)

CONFIG_SCHEMA = (
    cv.Schema(
        {
            cv.GenerateID(): cv.declare_id(JuraCoffee),
            cv.Optional(CONF_SINGLE_ESPRESSO): cv.use_id(sensor.Sensor),
            cv.Optional(CONF_DOUBLE_ESPRESSO): cv.use_id(sensor.Sensor),
            cv.Optional(CONF_COFFEE): cv.use_id(sensor.Sensor),
            cv.Optional(CONF_DOUBLE_COFFEE): cv.use_id(sensor.Sensor),
            cv.Optional(CONF_CLEANINGS): cv.use_id(sensor.Sensor),
            cv.Optional(CONF_TRAY_STATUS): cv.use_id(text_sensor.TextSensor),
            cv.Optional(CONF_TANK_STATUS): cv.use_id(text_sensor.TextSensor),
        }
    )
    .extend(cv.polling_component_schema("60s"))
    .extend(uart.UART_DEVICE_SCHEMA)
)


async def to_code(config):
    var = cg.new_Pvariable(config[CONF_ID])
    await cg.register_component(var, config)
    await uart.register_uart_device(var, config)

    if CONF_SINGLE_ESPRESSO in config:
        cg.add(var.set_single_espresso(await cg.get_variable(config[CONF_SINGLE_ESPRESSO])))
    if CONF_DOUBLE_ESPRESSO in config:
        cg.add(var.set_double_espresso(await cg.get_variable(config[CONF_DOUBLE_ESPRESSO])))
    if CONF_COFFEE in config:
        cg.add(var.set_coffee(await cg.get_variable(config[CONF_COFFEE])))
    if CONF_DOUBLE_COFFEE in config:
        cg.add(var.set_double_coffee(await cg.get_variable(config[CONF_DOUBLE_COFFEE])))
    if CONF_CLEANINGS in config:
        cg.add(var.set_cleanings(await cg.get_variable(config[CONF_CLEANINGS])))
    if CONF_TRAY_STATUS in config:
        cg.add(var.set_tray_status(await cg.get_variable(config[CONF_TRAY_STATUS])))
    if CONF_TANK_STATUS in config:
        cg.add(var.set_tank_status(await cg.get_variable(config[CONF_TANK_STATUS])))
