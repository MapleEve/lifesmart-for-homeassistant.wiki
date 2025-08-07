← [上一页: 请求信息：](ZigBee-请求信息格式) | [下一页: 若失败则返回：](CloudAPI-若失败则返回)

---

### 回复信息：

若执行成功则返回：

```json
{
  "id": 10014,
  "code": 0,
  "message": {
    "homeid": 21463,
    "0": {
      "_added": true,
      "ExPainId": "F1D2F902559772D2",
      "Ieee": "00158D000150919D",
      "Value": {}
    },
    "14537": {
      "Ieee": "00158D0001DC5C28",
      "name": "lumi.plug",
      "manufacturerCode": 4447,
      "AllocateAddress": 1,
      "SecurityCapability": 0,
      "RxOnSleeping": 1,
      "DeviceType": 1,
      "ExPainId": "",
      "profile_id": 260,
      "PowerSource": 1,
      "AlternatePANCoordinator": 0,
      "Value": [
        {
          "writeOnly": false,
          "genre": 6,
          "id": "0006_1",
          "pollIntensity": 0,
          "units": "",
          "index": 0,
          "readOnly": false,
          "instance": 1,
          "type": "Unsigned_24",
          "label": "Basic"
        }
      ],
      "_added": true
    }
  }
}
```


---

← [上一页: 请求信息：](ZigBee-请求信息格式) | [下一页: 若失败则返回：](CloudAPI-若失败则返回)

[📋 返回目录](Home)