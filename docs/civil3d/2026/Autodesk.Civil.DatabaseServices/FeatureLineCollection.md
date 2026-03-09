Collection of feature lines that share a particular code. Multiple points in a single assembly may contain the same code, so feature lines can branch along a corridor. This collection represents a single interconnected series of feature lines branches.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesFeatureLineCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class FeatureLineCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorFeatureLine>
```

#### VB

```
Public NotInheritable Class FeatureLineCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of CorridorFeatureLine)
```

#### C++

```
public ref class FeatureLineCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorFeatureLine^>
```

The FeatureLineCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ConnectDirection](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f6c5f7c8-e1de-3646-25f1-628be34ba388.htm) | Gets or sets the connect direction for feature lines. |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b872486c-1c08-6aca-fc2c-184b5e59c675.htm) | Gets the ID of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/097081b5-9d3b-8bfa-de3e-fb38b14ba175.htm) | Gets the number of FeatureLine objects in this collection. |
|  | [FeatureLineCodeInfo](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/21e7dade-e075-2a05-5a25-5d46b07c1af5.htm) | Gets the object that contains information about the code used to construct the FeatureLine. |
|  | [IsConnectExtraPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f994d211-a79e-2720-69e6-37465d46c6c6.htm) | Gets or sets whether the collection connects extra points. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6e1733ae-d6af-3ed8-8440-46d78c031561.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0d87b047-3724-447d-8314-6c11e19fe51f.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator that can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95a570cc-3bd9-dcfb-c498-7b6558a8c970.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator that can be used to enumerate this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
