← [上一页: ListNodes](ZigBee-ListNodes) | [下一页: SoftReboot](ZigBee-SoftReboot)

---

### GetNodeInfo

获取ZigBee设备节点信息。该命令需要actargs参数提供me或idx属性，指示是哪个ZigBee节点。

Request参数示例：

```json
{
  "agt": "AGT",
  "act": "GetNodeInfo",
  "actargs": "{\"me\": \"6df0\"}"
}
```

返回的数据该ZigBee节点的相关规格以及属性的集合。具体参数的含义需要参考ZigBee标准。Response示例：

```json
{
  "code": 0,
  "message": {
    "Ieee": "000D6F000FE6E4E4",
    "name": "On/Off_Plug",
    "manufacturerCode": 4401,
    "AllocateAddress": 1,
    "SecurityCapability": 0,
    "RxOnSleeping": 1,
    "DeviceType": 1,
    "ExPainId": "",
    "profile_id": 260,
    "PowerSource": 1,
    "AlternatePANCoordinator": 0,
    "LastLQI": 0,
    "LastRSSI": 0,
    "Model_name": "SZ-ESW02N iJPZ3",
    "Manu_name": "Sercomm Corp.",
    "Hwver": 16,
    "Applver": 18,
    "Value": {
      "writeOnly": false,
      "genre": 6,
      "id": "0006_1",
      "pollIntensity": 0,
      "label": "Basic",
      "readOnly": false,
      "units": "",
      "index": 0,
      "type": "BOOL_8",
      "instance": 1,
      "value": 0,
      "default": 0
    },
    "_added": true
  }
}
```

- **Ieee**: 标识ZigBee设备的唯一标识码
- **name**: 标识ZigBee设备名称
- **manufacturerCode**: 标识生产商编码
- **manu_name**: 标识生产商名称
- **Model_name**: 标识设备模型名称
- **Hwver**: 标识设备硬件版本
- **LastRSSI/LastLQI**: 标识设备最近一次信号RSSI/LQI
- **BVMT**: Battery Voltage Min Threshold
- **BVT1**: Battery Voltage Threshold1
- **BVT2**: Battery Voltage Threshold 2
- **BVT3**: Battery Voltage Threshold 3
- **CVer**: Current File Version
- **Value**: 标识ZigBee设备 IOs 信息，可以直接参考EpGet/EpGetAll方法返回的设备data信息
- **IOLHver**: IO 门锁 leader 硬件版本号
- **IOLFver**: IO 门锁 leader 固件版本号
- **IODHver**: IO 门锁 门锁 硬件版本号
- **IODFver**: IO 门锁 门锁 硬件版本号
- **IOBHver**: IO 门锁 BLE 硬件版本号
- **IOBFver**: IO 门锁 BLE 硬件版本号
- **IOtype**: IO 门锁 型号
- **IOserial**: IO 门锁 序列号
- **IOBLEmac**: IO 门锁 BLE MAC
- **BtLevP**: 电池电量百分比


---

← [上一页: ListNodes](ZigBee-ListNodes) | [下一页: SoftReboot](ZigBee-SoftReboot)

[📋 返回目录](Home)