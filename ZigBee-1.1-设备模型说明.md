← [上一页: 1.概述](ZigBee-1.概述) | [下一页: 1.2 ZigBee设备规格](1.2-ZigBee设备规格)

---

## 1.1 设备模型说明

为了方便阐述该API，这里我们对LifeSmart的设备模型做个简要的说明，对一些术语作出说明。

我们以EpGet请求获取的数据为例：

```json
{
  "name": "Smart Switch",
  "agt": "A3EAAABtAEwQRzM0Njg5NA",
  "me": "2d11",
  "devtype": "SL_SW_IF3",
  "stat": 1,
  "data": {
    "L1": {
      "type": 129,
      "val": 1,
      "name": "Living"
    },
    "L2": {
      "type": 128,
      "val": 0,
      "name": "Study"
    },
    "L3": {
      "type": 129,
      "val": 1,
      "name": "Kid"
    }
  }
}
```

我们定义如下模型：

- **智慧中心(Agt)**： "A3EAAABtAEwQRzM0Njg5NA"
- **设备(EP)**： "2d11"，它标识设备，它是一个 SL_SW_IF3 类型的三联开关
- **设备属性(IO口)**： 设备的属性，可以用于读取状态，控制行为，L1、L2、L3它们都是设备的IO口，当然对于只读的IO口例如温度传感器，则只能读取状态，不能控制。
- **管理对象(MO)**： 泛指以上设备的总称，也可以包括AI对象，即MO可以是智慧中心，也可以是设备或者IO口，AI等。


---

← [上一页: 1.概述](ZigBee-1.概述) | [下一页: 1.2 ZigBee设备规格](1.2-ZigBee设备规格)

[📋 返回目录](Home)