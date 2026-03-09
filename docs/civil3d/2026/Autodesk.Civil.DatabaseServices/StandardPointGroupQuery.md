This class encapsulates a standard point group query.

## Inheritance Hierarchy

SystemObject\
  [Autodesk.Civil.DatabaseServicesPointGroupQuery](PointGroupQuery.md)\
    Autodesk.Civil.DatabaseServicesStandardPointGroupQuery\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class StandardPointGroupQuery : PointGroupQuery
```

#### VB

```
Public Class StandardPointGroupQuery
	Inherits PointGroupQuery
```

#### C++

```
public ref class StandardPointGroupQuery : public PointGroupQuery
```

The StandardPointGroupQuery type exposes the following members.

## Constructors

|  | Name | Description |
| --- | --- | --- |
|  | [StandardPointGroupQuery](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/19402eda-a55a-92b4-dede-1d57ea1e84c5.htm) | The constructor for StandardPointGroupQuery. |

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [ExcludeElevations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e6057579-4862-e99b-611f-aa4521e2fa42.htm) | Gets or sets a string that specifies excluded elevations. |
|  | [ExcludeFullDescriptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ae3e8dce-6627-20d1-c284-9f078f4ddb48.htm) | Gets or sets a string that specifies one or more full descriptions to match excluded points. |
|  | [ExcludeNames](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a52700fc-dbb2-1299-f6e3-7f4f64f7666b.htm) | Gets or sets a string that specifies excluded points by name. |
|  | [ExcludeNumbers](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8742171a-5146-5964-7fd5-33975ed36e9c.htm) | Gets or sets a string that specifies excluded point numbers. |
|  | [ExcludeRawDescriptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/550c9e4f-1d45-023f-b64f-1063cff43af3.htm) | Gets or sets a string that specifies one or more raw descriptions to match excluded points. |
|  | [IncludeAllPoints](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cafa1b41-5acd-d2dc-1b76-0d022139bfac.htm) | Gets or sets whether the "\_All Points" point group should be included. |
|  | [IncludeElevations](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dd57028c-5eef-3892-3a9f-98ca12529dd1.htm) | Gets or sets a string that specifies included elevations. |
|  | [IncludeFullDescriptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/d4acf8d4-b08d-21f8-ea6a-9442dd8f17ee.htm) | Gets or sets a string that specifies one or more full descriptions to match included points. |
|  | [IncludeNames](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/189ef2e1-fe39-761f-9fbc-0d5b83fb2318.htm) | Gets or sets a string that specifies included points by name. |
|  | [IncludeNumbers](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f2b13275-bf37-a3d0-ed70-11eca41090fb.htm) | Gets or sets a string that specifies included point numbers. |
|  | [IncludeRawDescriptions](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/994ab2be-f946-1e48-3415-23d650f275e5.htm) | Gets or sets a string that specifies one or more raw descriptions to match included points. |
|  | [PointGroups](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/dcc7b355-d5cf-47b8-7a8c-b85c24f0a5f7.htm) | Gets a collection of PointGroups matched by the point group query. |
|  | [QueryString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7a66c509-9133-7685-c2f6-01a119cf226a.htm) | Gets the query string for the query.  (Inherited from [PointGroupQuery](PointGroupQuery.md)) |
|  | [UseCaseSensitiveMatch](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e0d9bb80-5270-3731-6cb3-4e05141e0f6b.htm) | Gets or sets whether string matching (for example, for Raw Descriptions) should be case-sensitive.  (Inherited from [PointGroupQuery](PointGroupQuery.md)) |

## Remarks

This type of query is constructed by setting the various Include\* and
Exclude\* properties, and the QueryString is calculated. See the
[!:CustomPointGroupQuery] for a query object that lets you construct
complex selectors by setting the QueryString directly.

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
