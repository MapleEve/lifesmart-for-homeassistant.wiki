← [上一页: 4.5.30 NatureCtl 设置Nature面板首页按键等配置](CloudAPI-4.5.30-NatureCtl-设置Nature面板首页按键等配置) | [下一页: 6.发现协议](CloudAPI-6.发现协议)

---

## 5. 设备属性定义

OpenAPI接口分为两类，一类是查询设备类，一类是控制设备类；当对设备进行查询接口调用时，返回的数据信息中含有一些通用属性用于描述该设备，见：表5-1-1，另外不同的设备包含的其特有属性，如不同的IO控制口的属性信息说明，请参阅文档：

《LifeSmart智慧设备规格属性说明》  
表5-1-1通用属性说明

| Attribute   | Type   | RW | Description                 |
|:------------|:-------|:---|:----------------------------|
| devtype/cls | string | R  | 设备类型                        |
| name        | string | RW | 设备名称                        |
| agt         | string | R  | 设备所属智慧中心ID号                 |
| me          | string | R  | 设备ID (智慧中心下面唯一)             |
| stat        | int32  | R  | 是否处于在线状态 0:offline 1:online |
| data        | array  | R  | 设备下的Io控制口的信息                |

当对智慧设备进行控制类接口调用时，请参阅文档：《LifeSmart智慧设备规格属性说明》中对应需要控制的设备规格的属性说明设置控制参数，需要注意的是，其中某些属性没有针对OpenAPI进行开放，且只有标识为RW的属性才具有设置功能。


---

← [上一页: 4.5.30 NatureCtl 设置Nature面板首页按键等配置](CloudAPI-4.5.30-NatureCtl-设置Nature面板首页按键等配置) | [下一页: 6.发现协议](CloudAPI-6.发现协议)

[📋 返回目录](Home)