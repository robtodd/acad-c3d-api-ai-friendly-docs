The parcel style wrapper class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesParcelStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class ParcelStyle : StyleBase
```

#### VB

```
Public NotInheritable Class ParcelStyle
	Inherits StyleBase
```

#### C++

```
public ref class ParcelStyle sealed : public StyleBase
```

The ParcelStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [AreaFillHatchDisplayStyleModel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5c3288f2-b7ee-b700-d40d-18c690d667f1.htm) | **Obsolete.**  Gets the AeccDisplayStyle property that specifies, for the area fill hatch pattern, such Model display styles as color, linetype, plotstyle, etc. |
|  | [AreaFillHatchDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/459a7184-8836-d4c6-bf22-0c5c893a8795.htm) | **Obsolete.**  Gets the AeccDisplayStyle property that specifies, for the area fill hatch pattern, such Plan display styles as color, linetype, plotstyle, etc. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [NameTemplate](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8c27128d-2abd-e189-843b-a9f5bb5d4135.htm) | Gets or sets the parcel name template string. |
|  | [ObservePatternFillDistance](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/877496af-d618-a06b-6d75-0d98932f8a83.htm) | Gets or sets the boolean value that enables the use of the width of boundary area parcel setting, the offset distance from the parcel boundary. |
|  | [ParcelSegmentsMarkerStyle](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/42285abc-6444-0fd7-1500-0e460c634721.htm) | Gets or sets the segments marker style ObjectId. |
|  | [PatternFillDistance](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bbf1029a-b9bb-5134-8a32-c5556bdeac51.htm) | Gets or sets the width of the boundary area parcel setting, which is the offset distance from the parcel boundary. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetAreaFillHatchDisplayStyleModel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cb938f4b-27b0-d77f-9d75-74e546273563.htm) | Gets the AeccDisplayStyle property that specifies, for the area fill hatch pattern, such Model display styles as color, linetype, plotstyle, etc. |
|  | [GetAreaFillHatchDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/4adc0b9e-48ad-92a8-c9ac-c993c379f90d.htm) | Gets the AeccDisplayStyle property that specifies, for the area fill hatch pattern, such Plan display styles as color, linetype, plotstyle, etc. |
|  | [GetDisplayStyleModel](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/bc8441f2-9bbd-0abf-4736-9d6df90a2eb5.htm) | Gets the DisplayStyle object that specifies model display properties for the Parcel component. |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/694637d9-f29e-2182-cbcb-a20ef9806a0f.htm) | Gets the DisplayStyle object that specifies plan display properties for the Parcel component. |
|  | [GetDisplayStyleSection](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/260902c5-60eb-c2bf-2c87-4b4d8a5b7ef1.htm) | Gets the DisplayStyle object that specifies Section display properties for the Parcel component. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
