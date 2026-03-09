This class represents a region in an Alignment.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]\
    Autodesk.Civil.DatabaseServicesAlignmentRegion\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class AlignmentRegion : [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

#### VB

```
Public NotInheritable Class AlignmentRegion
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

#### C++

```
public ref class AlignmentRegion sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
```

The AlignmentRegion type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [EndStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/43e1fcb0-80b3-66a5-c998-ad3e8de9f217.htm) | Gets or sets the end station of the region. |
|  | [EntryTransition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/0a85dfd5-4e57-8564-d6c9-8ee1a14c311b.htm) | Gets the AlignmentTransition object located at the beginning of the AlignmentRegion. |
|  | [ExitTransition](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba6786cf-624b-f21a-647c-2a52b5124102.htm) | Gets the AlignmentTransition object located at the end of the AlignmentRegion. |
|  | [IncreasedWidth](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c2a34038-c509-c557-bad1-0c85096218a5.htm) | Gets or sets increased width from the standard. |
|  | [Length](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ed541612-9cee-f308-be64-214bd5539b08.htm) | Gets or sets the length of the region. |
|  | [Offset](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/57fef5e4-01ab-9703-699a-183b7e2e2081.htm) | Gets or sets the offset of the region. |
|  | [OffsetDist](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f28abf1c-de87-cc29-0502-8aec8861b07f.htm) | **Obsolete.**  Gets or sets the distance of offset. |
|  | [RegionType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/34704c10-a99a-c142-1523-311a88ba330d.htm) | Gets or sets the type of the region. |
|  | [StartStation](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/82ed494f-65ef-e464-91c6-60f937587fae.htm) | Gets or sets the start station of the region. |
|  | [WideningCriteria](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/99d78231-aa19-758b-123a-caf798fd27f4.htm) | Gets the widening criteria on the current AlignmentRegion. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Split](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/28b39630-c291-84ac-588e-c67d524a18ce.htm) | Split an AlignmentRegion in half creating a widening region with the second AlignmentRegion. |

## Remarks

AlignmentRegion are sections of an Alignment and can be Nominal, which indicates they are at an offset specified by the Alignment, or Specific, which represents created widenings and have a specific offset from the parent Alignment.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
