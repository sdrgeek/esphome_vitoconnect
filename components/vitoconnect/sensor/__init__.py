import esphome.codegen as cg
import esphome.config_validation as cv
from esphome.components import sensor
from esphome.const import CONF_ADDRESS, CONF_LENGTH

from .. import CONF_VITOCONNECT_ID, CONF_BIT_MASK, VitoConnect, vitoconnect_ns
CONF_SIGN = "is_signed"

DEPENDENCIES = ["vitoconnect"]
OPTOLINKSensor = vitoconnect_ns.class_("OPTOLINKSensor", sensor.Sensor)

CONFIG_SCHEMA = sensor.sensor_schema(OPTOLINKSensor).extend(
    {
        cv.GenerateID(): cv.declare_id(OPTOLINKSensor),
        cv.GenerateID(CONF_VITOCONNECT_ID): cv.use_id(VitoConnect),
        cv.Required(CONF_ADDRESS): cv.uint16_t,
        cv.Required(CONF_LENGTH): cv.uint8_t,
        cv.Optional(CONF_BIT_MASK, default=0xffffffff): cv.uint32_t,
        cv.Optional(CONF_SIGN, default=False): cv.boolean,
    }
)


async def to_code(config):
    var = await sensor.new_sensor(config)

    # Add configuration to datapoint
    cg.add(var.setAddress(config[CONF_ADDRESS]))
    cg.add(var.setLength(config[CONF_LENGTH]))
    cg.add(var.setBitMask(config[CONF_BIT_MASK]))
    cg.add(var.setSign(config[CONF_SIGN]))

    # Add sensor to component hub (VitoConnect)
    hub = await cg.get_variable(config[CONF_VITOCONNECT_ID])
    cg.add(hub.register_datapoint(var))
