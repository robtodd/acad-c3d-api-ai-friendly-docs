## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesProfileOffsetProfileParameters\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class OffsetProfileParameters
```

#### VB

```
Public Class OffsetProfileParameters
```

#### C++

```
public ref class OffsetProfileParameters
```

The ProfileOffsetProfileParameters type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [ProfileOffsetProfileParameters](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b2934088-d077-1250-d64d-d6e0cb336103.htm) | This object contains the parameters for an offset profile, including stations list, and the parent profile and alignment. |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ParentAlignmentId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1afcfbcb-4e66-1fdd-e555-bf0150ed7a9c.htm) | Gets the profile's parent profile Id. This property is only valid when this profile is an offset profile. |
|  | [ParentProfileId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/e6ac90b2-c36e-3074-7a4e-1b800a3e1d19.htm) | Gets the profile's parent offset alignment Id. This property is only valid when this profile is an offset profile and the parent alignment is an offset alignment. |
|  | [Stations](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/d9005f8a-b288-254d-0402-497b6eaa7fe5.htm) | Gets or sets the offset profile's stations list, containing stations, slopes and descriptions. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
