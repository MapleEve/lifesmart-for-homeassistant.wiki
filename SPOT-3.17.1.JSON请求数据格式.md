← [上一页: 3.17.GetRemoteFeature 获取遥控器特性](3.17.GetRemoteFeature-获取遥控器特性) | [下一页: 3.17.2.获取空调遥控器特性范例](SPOT-3.17.2.获取空调遥控器特性范例)

---

### 3.17.1.JSON请求数据格式

| Type                | Definition             | Must | Description                                                                            |
|---------------------|------------------------|------|----------------------------------------------------------------------------------------|
| Interface Name      | GetRemoteFeature       |      | 获取遥控器特性。对于空调类遥控器，可以获取其支持的能力，例如是否支持制热，温度设置范围等。对于非空调类遥控器，可以获取其键值集合，例如电视遥控器，其键值有"POWER"等。 |
| Partial URL         | irapi.GetRemoteFeature | Y    |                                                                                        |
| Content Type        | application/json       | Y    |                                                                                        |
| HTTP Method         | HTTP POST              | Y    |                                                                                        |
| **Request Content** | **system**             |      |                                                                                        |
|                     | &emsp;`ver`            | Y    | 1.0                                                                                    |
|                     | &emsp;`lang`           | Y    | en                                                                                     |
|                     | &emsp;`sign`           | Y    | 签名值                                                                                    |
|                     | &emsp;`userid`         | Y    | User ID                                                                                |
|                     | &emsp;`appkey`         | Y    | appkey                                                                                 |
|                     | &emsp;`did`            | O    | (可选)终端唯一id                                                                             |
|                     | &emsp;`time`           | Y    | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                           |
|                     | **method**             | Y    | GetRemoteFeature                                                                       |
|                     | **params**             |      |                                                                                        |
|                     | &emsp;`category`       | Y    | 遥控器类别                                                                                  |
|                     | &emsp;`brand`          | Y    | 品牌类别，如果查询已经创建的遥控器，这个参数可以填写空字符串""                                                       |
|                     | &emsp;`idx`            | O    | 遥控器的idx，如果查询码库里的遥控器特性请提供这个参数，否则提供agt与ai参数                                              |
|                     | &emsp;`agt`            | O    | 欲查询超级碗的agt，如果查询已经创建的遥控器请提供这个参数，否则提供idx即可                                               |
|                     | &emsp;`ai`             | O    | 欲查询的遥控器的id，请查看GetRemoteList的返回消息，如果查询已经创建的遥控器请提供这个参数，否则提供idx即可                         |
|                     | **id**                 | Y    | 消息id号                                                                                  |


---

← [上一页: 3.17.GetRemoteFeature 获取遥控器特性](3.17.GetRemoteFeature-获取遥控器特性) | [下一页: 3.17.2.获取空调遥控器特性范例](SPOT-3.17.2.获取空调遥控器特性范例)

[📋 返回目录](Home)