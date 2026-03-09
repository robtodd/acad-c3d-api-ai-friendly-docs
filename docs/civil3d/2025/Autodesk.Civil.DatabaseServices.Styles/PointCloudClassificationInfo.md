The PointCloudClassificationInfo class.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServices.StylesPointCloudClassificationInfo\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class PointCloudClassificationInfo : IDisposable
```

#### VB

```
Public Class PointCloudClassificationInfo
	Implements IDisposable
```

#### C++

```
public ref class PointCloudClassificationInfo : IDisposable
```

The PointCloudClassificationInfo type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Color](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8a5e4703-3edc-6d50-f375-3e15fc98ce42.htm) | Gets or sets the color to assign to the selected LiDAR point class. |
|  | [LayerId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5d8a05be-d1f0-5da5-4833-1f5de71908ea.htm) | Gets or sets the layer by objectId for selected LiDAR point class. |
|  | [Selected](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/c18ad43a-9e36-89c3-bfc5-89cbd8d2cdf1.htm) | Gets or sets the value to point out whether the LiDAR point class is selected. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f18157a6-0d07-9600-9675-3a0265164e26.htm) | Releases all resources used by the PointCloudClassificationInfo |

## Remarks

This Class should be set to PointCloudStyle::ClassificationInfos by index when PointCloudPointStyle::PointsColorScheme is applied to Classification.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
