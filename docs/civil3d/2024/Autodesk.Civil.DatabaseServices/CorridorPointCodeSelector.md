This class exposes functionality for selecting and un-selecting point types.
It is used to select points for export.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesCorridorPointCodeSelector\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class CorridorPointCodeSelector : IEnumerable<CorridorPointCodeOption>
```

#### VB

```
Public Class CorridorPointCodeSelector
	Implements IEnumerable(Of CorridorPointCodeOption)
```

#### C++

```
public ref class CorridorPointCodeSelector : IEnumerable<CorridorPointCodeOption^>
```

The CorridorPointCodeSelector type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorPointCodeSelector](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/93e83f83-587d-7756-37c4-246a94e8eb7f.htm) | Initializes a new instance of the CorridorPointCodeSelector class |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/848aba15-e70f-82da-be0c-7fc98d356e60.htm) | Gets the number of CorridorPiontCodeOption objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/018c0985-d4fc-fa84-c4b9-69f999851336.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f4e667bd-0328-564c-850b-a0b7dc1726b3.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetAllCodes](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/dd9f6d5e-e372-c14f-b125-84190ec004be.htm) | Gets all feature line codes. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/6c036cc9-3e29-6331-88ff-2c21e8bc67c3.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator that can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/0e4a36f2-eac6-1c20-d5bc-a4e68631c3d3.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator that can be used to enumerate this collection. |
|  | [SelectAll](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ce9ce39f-c70f-ffaa-7d13-f42fcbe0e1e6.htm) | Selects all supported corridor feature line points. |
|  | [UnSelectAll](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/267ef534-b700-47a0-a351-1e2286f1b02e.htm) | De-selects all supported corridor feature line points. |

## Remarks

The class provides an interface to specify which corridor points should be selected for export. Each point
type contains a code name, and points with the same code name represent feature lines. With this class you can
specify which feature line points should be exported as COGO points.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)

[CorridorPointCodeOption class](CorridorPointCodeOption.md)

ExportFeatureLinesAsCogoPoints(String, CorridorPointCodeSelector)

ExportFeatureLinesAsCogoPoints(String, CorridorPointCodeSelector, BaseLineRange)
