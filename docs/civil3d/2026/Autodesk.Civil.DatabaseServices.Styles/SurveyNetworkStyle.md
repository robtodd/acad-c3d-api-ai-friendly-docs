The alignment style wrapper class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesSurveyNetworkStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SurveyNetworkStyle : StyleBase
```

#### VB

```
Public NotInheritable Class SurveyNetworkStyle
	Inherits StyleBase
```

#### C++

```
public ref class SurveyNetworkStyle sealed : public StyleBase
```

The SurveyNetworkStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ErrorEllipseScaleFactor](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/88182a56-29a5-3cec-c216-dd1238d69a63.htm) | Specifies a scale factor for displaying an error ellipse of a survey network. |
|  | [ExaggerateElevationBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4890f610-537d-a009-6afd-e533e9263e04.htm) | Gets or sets the double value by which the surface object component elevation values are scaled. |
|  | [FlattenToElevationBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8a1d448a-1549-4d91-f37f-5392c6b4cc28.htm) | Gets or sets the double value to which the surface object component is flattened, or projected. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [KnownControlPointsMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/5d6cb808-5ce4-60d8-a75d-f884713c7962.htm) | Specifies a marker style for known (fixed) control points in the survey network. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [NetworkDisplayMode](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/3d1e2b03-9adf-3590-ad03-2b6e5fbc812e.htm) | Specifies the display mode for figure elevations in the drawing. |
|  | [NonControlPointsMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e5e0e1d5-9d7e-4def-b49e-7032e597a7a1.htm) | Specifies a marker style for non control points in the survey network. |
|  | [SideshotPointsMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/01fb21ba-bc4f-b092-6846-3dd53f8fdae4.htm) | Specifies a marker style for the sideshot points in the survey network. |
|  | [ToleranceErrorPointsMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/aa78a941-e47e-3fd5-32f6-dfaf2cc1d763.htm) | Specifies a marker style for the tolerance error points in the survey network. |
|  | [UnknownControlPointsMarkerStyleId](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f9322ee5-2fbc-d186-e4f8-18361f4a95e2.htm) | Specifies a marker style for the unknown control points in the survey network. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/389242fb-6b65-ec3b-38e5-b09d6cb65901.htm) | Gets the DisplayStyle object that specifies the SurveyFigure model display components. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/17bcd393-e55d-1fbe-679f-0a0117027727.htm) | Gets the DisplayStyle object that specifies the SurveyFigure plan display components. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
