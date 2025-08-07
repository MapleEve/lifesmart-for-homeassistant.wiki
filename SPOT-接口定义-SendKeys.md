← [上一页: 3.8.SendKeys 发送普通遥控器的按键指令](3.8.SendKeys-发送普通遥控器的按键指令) | [下一页: • idx和ai:](SPOT-idx和ai)

---

### 接口定义: SendKeys

| 类型                  | 定义               | 必须 | 描述                                         |
|:--------------------|:-----------------|:---|:-------------------------------------------|
| Interface Name      | SendKeys         |    | 发送普通遥控器的按键指令                               |
| Partial URL         | irapi.SendKeys   | Y  |                                            |
| Content Type        | application/json | Y  |                                            |
| HTTP Method         | HTTP POST        | Y  |                                            |
| **Request Content** | **system**       |    |                                            |
|                     | &emsp;`ver`      | Y  | 1.0                                        |
|                     | &emsp;`lang`     | Y  | en                                         |
|                     | &emsp;`sign`     | Y  | 签名值                                        |
|                     | &emsp;`userid`   | Y  | User ID                                    |
|                     | &emsp;`appkey`   | Y  | appkey                                     |
|                     | &emsp;`did`      | O  | (可选)终端唯一id                                 |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒               |
|                     | **method**       | Y  | SendKeys                                   |
|                     | **params**       |    |                                            |
|                     | &emsp;`agt`      | Y  | 欲操作的超级碗的agt，请查看EpGetAllAgts的返回消息           |
|                     | &emsp;`me`       | Y  | 欲操作的超级碗的me，请查看EpGetAll的返回消息                |
|                     | &emsp;`category` | Y  | 欲操作的遥控器的category，请查看GetCategory的返回消息       |
|                     | &emsp;`brand`    | Y  | 欲操作的遥控器的brand，请查看GetBrands的返回消息            |
|                     | &emsp;`idx`      | O  | 欲操作的遥控器的idx，请查看GetRemoteIdxs的返回消息          |
|                     | &emsp;`ai`       | O  | 欲操作的遥控器的id（超级碗已经建好的），请查看GetRemoteList的返回消息 |
|                     | &emsp;`keys`     | Y  | 相应遥控器的键值，需要列表转化成JSON格式字符串赋值给keys，并参加签名     |
|                     | **id**           | Y  | 消息id号                                      |

### 【Notes】

• keys：可填入多个键值

例如："keys"："[\"POWER\"，\"1\"，\"2\",\"3\"]"表示将向超级碗发送"POWER"，"1"，"2"，"3"四个按键


---

← [上一页: 3.8.SendKeys 发送普通遥控器的按键指令](3.8.SendKeys-发送普通遥控器的按键指令) | [下一页: • idx和ai:](SPOT-idx和ai)

[📋 返回目录](Home)