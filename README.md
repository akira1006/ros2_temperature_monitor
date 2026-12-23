# ros2_temperature_monitor

![ROS 2 Temperature Monitor Test](https://github.com/akira1006/ros2_temperature_monitor/actions/workflows/test.yml/badge.svg)
 
## 概要
 
`ros2_temperature_monitor`は、ROS 2のトピック通信を利用して、入力された温度を判定するパッケージです。
 
温度の数値を受信し、「正常」「注意」「危険」の3段階で判定します。
 
外部の温度センサーなどを使用せず、ターミナルから数値を入力して実行できます。
 
判定基準は以下のとおりです。
 
| 温度 | 判定結果 |
|---|---|
| 30℃未満 | 正常 |
| 30℃以上40℃未満 | 注意 |
| 40℃以上 | 危険 |
 
## 使用例
 
### パッケージのビルド
 
ROS 2 JazzyがインストールされたUbuntu環境で実行します。
 
```bash
cd ~/ros2_ws
colcon build --packages-select ros2_temperature_monitor
source install/setup.bash
```
 
### 温度異常判定ノードの起動
 
次のコマンドで実行できます。
 
```bash
ros2 run ros2_temperature_monitor temperature_monitor
```
 
### 温度の入力
 
別のターミナルで以下のコマンドを実行します。
 
```bash
ros2 topic pub --once /temperature std_msgs/msg/Float32 "{data: 25.0}"
```
 
実行結果：
 
```text
温度: 25.0 ℃ 判定: 正常
```
 
35℃を入力する場合：
 
```bash
ros2 topic pub --once /temperature std_msgs/msg/Float32 "{data: 35.0}"
```
 
実行結果：
 
```text
温度: 35.0 ℃ 判定: 注意
```
 
45℃を入力する場合：
 
```bash
ros2 topic pub --once /temperature std_msgs/msg/Float32 "{data: 45.0}"
```
 
実行結果：
 
```text
温度: 45.0 ℃ 判定: 危険
```
 
### 判定結果の確認
 
別のターミナルで以下のコマンドを実行します。
 
```bash
ros2 topic echo /temperature_status
```
 
35℃を入力した場合の出力例：
 
```text
data: 注意
```
 
## ROS 2の通信
 
このパッケージでは、以下のトピックを使用します。
 
| トピック名 | メッセージ型 | 内容 |
|---|---|---|
| /temperature | std_msgs/msg/Float32 | 入力温度 |
| /temperature_status | std_msgs/msg/String | 判定結果 |
 
## 必要なソフトウェア
 
- Ubuntu
- ROS 2 Jazzy
- Python 3
- colcon
 
## テスト環境
 
- Ubuntu
- ROS 2 Jazzy
 
## ライセンス
 
- このソフトウェアパッケージは、3条項BSDライセンスの下で再頒布および使用が許可されます。
- © 2026 Hikaru Sawaya
