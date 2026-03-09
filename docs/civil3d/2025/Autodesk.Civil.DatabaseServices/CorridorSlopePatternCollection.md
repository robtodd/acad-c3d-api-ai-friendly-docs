A collection of slope pattern (CorridorSlopePattern) objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesCorridorSlopePatternCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class CorridorSlopePatternCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorSlopePattern>
```

#### VB

```
Public NotInheritable Class CorridorSlopePatternCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of CorridorSlopePattern)
```

#### C++

```
public ref class CorridorSlopePatternCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<CorridorSlopePattern^>
```

The CorridorSlopePatternCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b75a93f9-7ece-9d76-baf5-7856f6400e27.htm) | Gets the ID of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/15de9956-2027-7d95-a4da-e6e35c79d5c0.htm) | Gets the number of CorridorSlopePattern objects in this collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7234ba7f-c149-13ba-166d-7fb588b6197f.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4e0bcc56-c464-cd53-e36f-0e36934017eb.htm) | Creates a CorridorSlopePattern with two feature lines and the style. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5b87b75a-3bf0-e7fa-ce4e-7622d6cb7cd0.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator that can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/62d9242f-6045-6665-8fe9-0c814e5df249.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator that can be used to enumerate this collection. |
|  | [Remove](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0d70d857-744e-9f54-af04-b7c3f9f0c6f9.htm) | Removes the given CorridorSlopePattern object. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/141d98d8-2b50-19ee-a821-221c6b45525f.htm) | Removes CorridorSlopePattern object with the given index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
